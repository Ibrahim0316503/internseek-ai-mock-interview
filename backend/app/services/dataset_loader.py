import pandas as pd
from typing import List, Dict
from app.models.question import Question
import ast
import random
import re


class DatasetLoader:
    def __init__(self, dataset_path: str):
        """Initialize the dataset loader"""
        self.dataset_path = dataset_path
        self.df = None
        self.load_dataset()

    def load_dataset(self):
        """Load the Excel dataset into memory"""
        try:
            self.df = pd.read_excel(self.dataset_path)

            # Rename dataset columns to match backend model names
            self.df = self.df.rename(columns={
                "ideal_answer": "expected_answer",
                "difficulty": "level",
                "category": "domain",
                "source_type": "question_type"
            })

            required_columns = [
                "question",
                "role",
                "experience",
                "level",
                "domain",
                "question_type",
                "expected_answer",
                "keywords"
            ]

            missing_columns = [col for col in required_columns if col not in self.df.columns]
            if missing_columns:
                raise ValueError(f"Dataset missing required columns: {missing_columns}")

            # Remove broken rows
            self.df = self.df.dropna(subset=["question", "role", "level", "expected_answer"])

            # Clean text columns
            self.df["question"] = self.df["question"].astype(str).str.strip()
            self.df["role"] = self.df["role"].astype(str).str.strip()
            self.df["level"] = self.df["level"].astype(str).str.strip()
            self.df["domain"] = self.df["domain"].astype(str).str.strip()
            self.df["question_type"] = self.df["question_type"].astype(str).str.strip()
            self.df["expected_answer"] = self.df["expected_answer"].astype(str).str.strip()

            # Remove duplicate questions
            self.df = self.df.drop_duplicates(
                subset=["question", "role", "level"],
                keep="first"
            ).reset_index(drop=True)

            # Reset clean IDs
            self.df["id"] = range(1, len(self.df) + 1)

            # Add missing optional columns
            if "subdomain" not in self.df.columns:
                self.df["subdomain"] = self.df["domain"]
            else:
                self.df["subdomain"] = self.df["subdomain"].fillna(self.df["domain"]).astype(str).str.strip()

            if "topic" not in self.df.columns:
                self.df["topic"] = self.df["domain"]
            else:
                self.df["topic"] = self.df["topic"].fillna(self.df["domain"]).astype(str).str.strip()

            if "difficulty_score" not in self.df.columns:
                self.df["difficulty_score"] = self.df["level"].apply(self._level_to_score)

            if "time_limit_sec" not in self.df.columns:
                self.df["time_limit_sec"] = self.df["level"].apply(self._level_to_time)

            # Clean expected answer text
            self.df["expected_answer"] = self.df.apply(
                lambda row: self._clean_expected_answer(
                    row["expected_answer"],
                    row["question"]
                ),
                axis=1
            )

            # Improve keywords based on question intent
            self.df["keywords"] = self.df.apply(
                lambda row: self._improve_keywords(
                    row["keywords"],
                    row["question"],
                    row["domain"]
                ),
                axis=1
            )

            # Skills used in dashboard/session summary
            self.df["skills"] = self.df["keywords"]

            # Remove rows with no keywords
            self.df = self.df[self.df["keywords"].apply(lambda x: len(x) > 0)].reset_index(drop=True)

            print(f"✓ Dataset loaded: {len(self.df)} clean questions")
            print(f"✓ Roles available: {len(self.get_all_roles())}")
            print(f"✓ Levels available: {self.get_all_levels()}")

        except Exception as e:
            print(f"✗ Error loading dataset: {e}")
            raise

    def _parse_list(self, value):
        """Parse string/list values into a clean Python list"""
        if isinstance(value, list):
            return [
                str(item).strip().lower()
                for item in value
                if str(item).strip()
            ]

        if pd.isna(value):
            return []

        if isinstance(value, str):
            value = value.strip()

            if not value:
                return []

            try:
                parsed = ast.literal_eval(value)
                if isinstance(parsed, list):
                    return [
                        str(item).strip().lower()
                        for item in parsed
                        if str(item).strip()
                    ]
            except Exception:
                pass

            return [
                item.strip().lower()
                for item in value.split(",")
                if item.strip()
            ]

        return []

    def _clean_expected_answer(self, expected_answer: str, question: str) -> str:
        """Remove repeated question text from expected answer"""
        expected_answer = str(expected_answer).strip()
        question = str(question).strip()

        if question:
            expected_answer = re.sub(
                re.escape(question),
                "",
                expected_answer,
                flags=re.IGNORECASE
            ).strip()

        expected_answer = " ".join(expected_answer.split())

        if not expected_answer:
            expected_answer = (
                "A strong answer should clearly address the question, "
                "provide relevant details, and include a practical example where possible."
            )

        return expected_answer

    def _improve_keywords(self, keywords_value, question: str, domain: str) -> list:
        """Create better scoring keywords based on question intent"""
        original_keywords = self._parse_list(keywords_value)

        question_lower = str(question).lower()
        domain_lower = str(domain).lower()
        combined_text = question_lower + " " + domain_lower

        selected_keywords = []

        # Question-specific keywords
        if "fail" in question_lower or "failed" in question_lower or "mistake" in question_lower:
            selected_keywords = [
                "mistake",
                "responsibility",
                "feedback",
                "improve",
                "review"
            ]

        elif "feedback" in question_lower:
            selected_keywords = [
                "feedback",
                "listen",
                "understand",
                "respect",
                "improve"
            ]

        elif "disagreement" in question_lower or "disagree" in question_lower or "conflict" in question_lower:
            selected_keywords = [
                "conflict",
                "listen",
                "respect",
                "communicate",
                "resolve"
            ]

        elif "teamwork" in question_lower or "teammate" in question_lower or "team" in question_lower:
            selected_keywords = [
                "team",
                "collaboration",
                "communication",
                "support",
                "trust"
            ]

        elif "motivate" in question_lower or "motivation" in question_lower or "passion" in question_lower:
            selected_keywords = [
                "motivation",
                "goal",
                "growth",
                "passion",
                "challenge"
            ]

        elif "mentor" in question_lower or "leadership" in question_lower or "lead " in question_lower:
            selected_keywords = [
                "lead",
                "guide",
                "support",
                "responsibility",
                "communication"
            ]

        elif "workday" in question_lower or "work style" in combined_text:
            selected_keywords = [
                "process",
                "organize",
                "priority",
                "task",
                "time"
            ]

        elif "problem" in question_lower or "solve" in question_lower or "solution" in question_lower:
            selected_keywords = [
                "problem",
                "solution",
                "analyze",
                "decision",
                "resolve"
            ]

        # Domain fallback
        if not selected_keywords:
            domain_keyword_map = {
                "adaptability": ["change", "learn", "adjust", "flexible", "improve"],
                "team collaboration": ["team", "collaboration", "communication", "support", "trust"],
                "leadership": ["lead", "guide", "motivate", "responsibility", "example"],
                "motivation": ["motivation", "goal", "growth", "passion", "challenge"],
                "work style": ["process", "organize", "priority", "task", "time"],
                "problem": ["problem", "solution", "analyze", "resolve", "decision"],
                "communication": ["communicate", "clarity", "listen", "explain", "understand"]
            }

            for key, values in domain_keyword_map.items():
                if key in domain_lower:
                    selected_keywords = values
                    break

        # Last fallback: original dataset keywords
        if not selected_keywords:
            selected_keywords = original_keywords

        final_keywords = []

        for kw in selected_keywords:
            kw = str(kw).strip().lower()
            if kw and kw not in final_keywords:
                final_keywords.append(kw)

        return final_keywords[:6]

    def _level_to_score(self, level: str) -> float:
        level = str(level).lower().strip()

        if level == "easy":
            return 1.0
        if level == "medium":
            return 2.0
        if level == "hard":
            return 3.0

        return 1.0

    def _level_to_time(self, level: str) -> int:
        level = str(level).lower().strip()

        if level == "easy":
            return 90
        if level == "medium":
            return 120
        if level == "hard":
            return 180

        return 120

    def get_all_roles(self) -> List[str]:
        """Get unique roles from dataset"""
        return sorted(self.df["role"].dropna().unique().tolist())

    def get_all_levels(self) -> List[str]:
        """Get unique difficulty levels"""
        preferred_order = ["Easy", "Medium", "Hard"]
        available = self.df["level"].dropna().unique().tolist()

        ordered = [level for level in preferred_order if level in available]
        remaining = sorted([level for level in available if level not in preferred_order])

        return ordered + remaining

    def get_all_domains(self) -> List[str]:
        """Get unique domains"""
        return sorted(self.df["domain"].dropna().unique().tolist())

    def filter_questions(
        self,
        role: str = None,
        level: str = None,
        domain: str = None,
        question_type: str = None,
        limit: int = 10
    ) -> List[Question]:
        """Filter questions based on criteria and prevent repeated questions"""
        filtered_df = self.df.copy()

        if role:
            filtered_df = filtered_df[
                filtered_df["role"].str.lower() == role.lower()
            ]

        if level:
            filtered_df = filtered_df[
                filtered_df["level"].str.lower() == level.lower()
            ]

        if domain:
            filtered_df = filtered_df[
                filtered_df["domain"].str.lower() == domain.lower()
            ]

        if question_type:
            filtered_df = filtered_df[
                filtered_df["question_type"].str.lower() == question_type.lower()
            ]

        # Fallbacks
        if len(filtered_df) < limit and role:
            filtered_df = self.df[
                self.df["role"].str.lower() == role.lower()
            ].copy()

        if len(filtered_df) < limit and level:
            filtered_df = self.df[
                self.df["level"].str.lower() == level.lower()
            ].copy()

        if len(filtered_df) < limit:
            filtered_df = self.df.copy()

        filtered_df = filtered_df.drop_duplicates(subset=["question"], keep="first")
        filtered_df = filtered_df.sample(
            frac=1,
            random_state=random.randint(1, 999999)
        )

        if len(filtered_df) > limit:
            filtered_df = filtered_df.head(limit)

        questions = []

        for _, row in filtered_df.iterrows():
            questions.append(self._row_to_question(row))

        return questions

    def get_question_by_id(self, question_id: int) -> Question:
        """Get a specific question by ID"""
        matched_rows = self.df[self.df["id"] == question_id]

        if matched_rows.empty:
            raise ValueError(f"Question with id {question_id} not found")

        row = matched_rows.iloc[0]
        return self._row_to_question(row)

    def _row_to_question(self, row) -> Question:
        return Question(
            id=int(row["id"]),
            role=str(row["role"]),
            domain=str(row["domain"]),
            subdomain=str(row["subdomain"]),
            topic=str(row["topic"]),
            level=str(row["level"]),
            difficulty_score=float(row["difficulty_score"]),
            question_type=str(row["question_type"]),
            question=str(row["question"]),
            expected_answer=str(row["expected_answer"]),
            keywords=row["keywords"],
            skills=row["skills"],
            time_limit_sec=int(row["time_limit_sec"])
        )

    def get_stats(self) -> Dict:
        """Get dataset statistics"""
        return {
            "total_questions": len(self.df),
            "roles": self.get_all_roles(),
            "levels": self.get_all_levels(),
            "domains": self.get_all_domains(),
            "question_types": self.df["question_type"].dropna().unique().tolist()
        }