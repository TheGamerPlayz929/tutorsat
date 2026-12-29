from dataclasses import asdict

from ..core.framework import get_domain
from ..core.rng import derive_seed, rng_for
from .base import GenerationError, Question, draw_irt_params
from . import hard_math, math_gen, rw_gen
from .difficulty import profile_from_dict, score_difficulty

GENERATORS = {}
GENERATORS.update(hard_math.upgrade(math_gen.GENERATORS))
GENERATORS.update(rw_gen.RW_GENERATORS)


def supported_skills():
    return set(GENERATORS.keys())


class QuestionBank:
    """Fills blueprint cells with concrete questions via seeded generators."""

    def __init__(self, master_seed=None):
        self.master_seed = master_seed if master_seed is not None else 0

    def make(self, cell, item_seq: int, master_seed=None, salt=None,
             avoid=None) -> Question:
        domain_id, skill_id, difficulty = cell  # requested / template difficulty
        seed = self.master_seed if master_seed is None else master_seed
        gen = GENERATORS.get(skill_id)
        if gen is None:
            raise GenerationError(f"no generator for skill '{skill_id}'")
        avoid = avoid if avoid is not None else set()
        best = None
        best_rank = None
        # A HARD cell retries until a candidate passes the gate (§5, §10);
        # an unseen prompt is preferred over a repeat.
        for attempt in range(12):
            rng = rng_for(seed, "item", salt, item_seq, domain_id, skill_id,
                          difficulty, attempt)
            candidate = gen(rng, difficulty)
            prof = profile_from_dict(candidate.get("difficulty_profile"))
            if prof is None:
                # Generator supplies no profile: nothing to validate, so keep
                # the requested tier instead of demoting it to easy.
                tier = difficulty
            else:
                tier, _, prof = score_difficulty(candidate, prof)
            passes = difficulty != "hard" or tier == "hard"
            rank = (passes, candidate["prompt"] not in avoid)
            if best is None or rank > best_rank:
                best, best_rank = (candidate, rng, prof, tier), rank
            if rank == (True, True):
                break
        payload, chosen_rng, chosen_profile, chosen_instance_tier = best
        rng = chosen_rng
        # Validated tier becomes the stored difficulty (§7 instance_difficulty)
        validated_difficulty = chosen_instance_tier if difficulty == "hard" else difficulty
        # If the validated tier differs from requested, use validated for ID hashing
        # so empirical calibration keys on true difficulty.
        id_difficulty = validated_difficulty
        a, b = draw_irt_params(rng, validated_difficulty)
        question_id = f"q-{derive_seed(seed, 'item', salt, item_seq, domain_id, skill_id, id_difficulty):016x}"
        section = get_domain(domain_id).section
        avoid.add(payload["prompt"])
        return Question(
            question_id=question_id,
            section=section,
            domain_id=domain_id,
            skill_id=skill_id,
            difficulty=validated_difficulty,
            a=round(a, 4),
            b=round(b, 4),
            prompt=payload["prompt"],
            choices=tuple(payload["choices"]),
            answer_index=int(payload["answer_index"]),
            explanation=payload["explanation"],
            difficulty_profile=asdict(chosen_profile) if chosen_profile else None,
        )

    def fill_blueprint(self, blueprint, section=None):
        """Expand a Blueprint into an ordered list of Questions.

        Ordering: cells are visited in the order stored in the blueprint; within a
        cell, items are generated with consecutive item_seq values. The blueprint's
        own seed salts the derivation so two blueprints never collide on ids.
        A per-session `avoid` set makes the bank reseed (bounded attempts) rather
        than repeat an identical prompt within one session; if a finite template
        pool is smaller than the requested count, the duplicate falls back through
        deterministically instead of failing.
        """
        questions = []
        seq = 0
        used_prompts = set()
        for cell, count in blueprint.counts:
            for _ in range(count):
                questions.append(self.make(cell, seq, salt=blueprint.seed,
                                           avoid=used_prompts))
                seq += 1
        return questions