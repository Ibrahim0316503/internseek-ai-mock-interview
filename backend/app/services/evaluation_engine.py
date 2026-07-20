from sentence_transformers import SentenceTransformer, util
from typing import List, Tuple
import re


class EvaluationEngine:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        print(f"Loading AI model: {model_name}...")
        self.model = SentenceTransformer(model_name)
        print("✓ AI model loaded successfully")

        self.semantic_weight = 0.50
        self.keyword_weight = 0.20
        self.quality_weight = 0.20
        self.completeness_weight = 0.10

    def evaluate_answer(self, user_answer: str, expected_answer: str, keywords: List[str]) -> dict:
        user_answer = user_answer.strip()

        if not user_answer:
            return {
                "score": 0.0,
                "semantic_score": 0.0,
                "keyword_score": 0.0,
                "quality_score": 0.0,
                "completeness_score": 0.0,
                "matched_keywords": [],
                "missing_keywords": keywords or [],
                "strengths": "No answer provided",
                "weaknesses": "Answer is empty",
                "improvement_suggestions": "Write a clear answer with examples and relevant details"
            }

        raw_semantic_score = self._calculate_semantic_similarity(user_answer, expected_answer)
        keyword_score, matched, missing = self._calculate_keyword_score(user_answer, keywords)
        quality_score = self._calculate_quality_score(user_answer)
        completeness_score = self._calculate_completeness_score(user_answer)

        semantic_score = self._calibrate_semantic_score(
            raw_semantic_score=raw_semantic_score,
            keyword_score=keyword_score,
            quality_score=quality_score,
            completeness_score=completeness_score
        )

        final_score = (
            semantic_score * self.semantic_weight
            + keyword_score * self.keyword_weight
            + quality_score * self.quality_weight
            + completeness_score * self.completeness_weight
        )

        final_score = max(0, min(10, final_score))

        strengths = self._generate_strengths(
            semantic_score=semantic_score,
            keyword_score=keyword_score,
            quality_score=quality_score,
            matched_keywords=matched
        )

        weaknesses = self._generate_weaknesses(
            semantic_score=semantic_score,
            keyword_score=keyword_score,
            quality_score=quality_score,
            completeness_score=completeness_score,
            missing_keywords=missing
        )

        suggestions = self._generate_suggestions(
            missing_keywords=missing,
            semantic_score=semantic_score,
            quality_score=quality_score,
            completeness_score=completeness_score
        )

        return {
            "score": round(final_score, 2),
            "semantic_score": round(semantic_score, 2),
            "keyword_score": round(keyword_score, 2),
            "quality_score": round(quality_score, 2),
            "completeness_score": round(completeness_score, 2),
            "matched_keywords": matched,
            "missing_keywords": missing,
            "strengths": strengths,
            "weaknesses": weaknesses,
            "improvement_suggestions": suggestions
        }

    def _calculate_semantic_similarity(self, user_answer: str, expected_answer: str) -> float:
        if not user_answer.strip() or not expected_answer.strip():
            return 0.0

        user_embedding = self.model.encode(user_answer, convert_to_tensor=True)
        expected_embedding = self.model.encode(expected_answer, convert_to_tensor=True)

        similarity = util.cos_sim(user_embedding, expected_embedding).item()
        score = max(0, min(10, similarity * 10))

        return score

    def _calibrate_semantic_score(
        self,
        raw_semantic_score: float,
        keyword_score: float,
        quality_score: float,
        completeness_score: float
    ) -> float:
        calibrated_score = raw_semantic_score

        if keyword_score >= 7 and quality_score >= 7 and completeness_score >= 7:
            calibrated_score = max(calibrated_score, 6.5)

        elif keyword_score >= 6 and quality_score >= 6:
            calibrated_score = max(calibrated_score, 5.8)

        elif quality_score >= 7 and completeness_score >= 7:
            calibrated_score = max(calibrated_score, 5.5)

        return max(0, min(10, calibrated_score))

    def _calculate_keyword_score(self, user_answer: str, keywords: List[str]) -> Tuple[float, List[str], List[str]]:
        if not keywords:
            return 10.0, [], []

        user_text = self._normalize_text(user_answer)
        matched = []
        missing = []

        for keyword in keywords:
            keyword_clean = self._normalize_text(str(keyword))

            if not keyword_clean:
                continue

            keyword_words = keyword_clean.split()

            exact_match = re.search(r"\b" + re.escape(keyword_clean) + r"\b", user_text)

            partial_match = False

            if len(keyword_words) > 1:
                partial_match = all(self._word_exists(word, user_text) for word in keyword_words)
            else:
                partial_match = self._word_exists(keyword_words[0], user_text)

            if exact_match or partial_match:
                matched.append(keyword)
            else:
                missing.append(keyword)

        score = (len(matched) / len(keywords)) * 10 if keywords else 10.0

        return score, matched, missing

    def _word_exists(self, word: str, text: str) -> bool:
        word = word.lower().strip()

        if not word:
            return False

        variants = {
            word,
            word.rstrip("s"),
            f"{word}s",
            f"{word}ed",
            f"{word}d",
            f"{word}ing"
        }

        if word.endswith("e") and len(word) > 2:
            variants.add(f"{word[:-1]}ing")

        for variant in variants:
            if variant and variant in text:
                return True

        return False

    def _calculate_quality_score(self, user_answer: str) -> float:
        text = user_answer.lower()
        word_count = len(user_answer.split())
        score = 0.0

        if word_count >= 15:
            score += 2.0

        if word_count >= 35:
            score += 2.0

        reasoning_words = [
            "because", "so", "therefore", "reason", "for example",
            "example", "result", "impact", "improve", "improving", "learn", "learning"
        ]

        if any(word in text for word in reasoning_words):
            score += 2.0

        professional_words = [
            "understand", "communicate", "team", "feedback", "respect",
            "responsibility", "solution", "improve", "learn", "collaborate",
            "professional", "carefully", "clarification"
        ]

        if any(word in text for word in professional_words):
            score += 2.0

        star_words = [
            "situation", "task", "action", "result", "challenge",
            "handled", "worked", "resolved", "achieved", "responding",
            "explained", "asked"
        ]

        if any(word in text for word in star_words):
            score += 2.0

        return max(0, min(10, score))

    def _calculate_completeness_score(self, user_answer: str) -> float:
        word_count = len(user_answer.split())

        if word_count < 5:
            return 1.0
        elif word_count < 15:
            return 4.0
        elif word_count < 30:
            return 6.0
        elif word_count < 60:
            return 8.0
        else:
            return 10.0

    def _normalize_text(self, text: str) -> str:
        text = str(text).lower()
        text = re.sub(r"[^a-z0-9\s\+\#\.]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def _generate_strengths(
        self,
        semantic_score: float,
        keyword_score: float,
        quality_score: float,
        matched_keywords: List[str]
    ) -> str:
        strengths = []

        if semantic_score >= 8:
            strengths.append("Strong conceptual alignment with the expected answer")
        elif semantic_score >= 6:
            strengths.append("Good understanding of the main idea")
        elif semantic_score >= 4:
            strengths.append("Basic understanding is present")

        if keyword_score >= 7:
            strengths.append("Good use of relevant key terms")

        if quality_score >= 7:
            strengths.append("Answer shows professional communication and reasoning")

        if matched_keywords:
            strengths.append(f"Included key terms: {', '.join(matched_keywords[:3])}")

        if not strengths:
            strengths.append("Attempt made, but answer needs more detail and structure")

        return " | ".join(strengths)

    def _generate_weaknesses(
        self,
        semantic_score: float,
        keyword_score: float,
        quality_score: float,
        completeness_score: float,
        missing_keywords: List[str]
    ) -> str:
        weaknesses = []

        if semantic_score < 5:
            weaknesses.append("Answer does not strongly match the expected concept")

        if keyword_score < 5 and missing_keywords:
            weaknesses.append(f"Missing important terms: {', '.join(missing_keywords[:3])}")

        if quality_score < 5:
            weaknesses.append("Answer needs clearer reasoning, example, or professional structure")

        if completeness_score < 6:
            weaknesses.append("Answer is too short and needs more explanation")

        if not weaknesses:
            return "No major weakness identified"

        return " | ".join(weaknesses)

    def _generate_suggestions(
        self,
        missing_keywords: List[str],
        semantic_score: float,
        quality_score: float,
        completeness_score: float
    ) -> str:
        suggestions = []

        if completeness_score < 6:
            suggestions.append("Give a longer answer with situation, action, and result")

        if semantic_score < 7:
            suggestions.append("Focus more on the main concept of the question")

        if quality_score < 7:
            suggestions.append("Add a real example and explain your reasoning clearly")

        if missing_keywords:
            suggestions.append(f"Try to include these concepts: {', '.join(missing_keywords[:3])}")

        suggestions.append("Practice answering in STAR format where possible")

        return " | ".join(suggestions)

    def set_weights(self, semantic_weight: float, keyword_weight: float):
        total = semantic_weight + keyword_weight

        if total <= 0:
            return

        self.semantic_weight = 0.50
        self.keyword_weight = 0.20
        self.quality_weight = 0.20
        self.completeness_weight = 0.10