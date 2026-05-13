import pandas as pd
from typing import List, Dict
from app.models.question import Question
import ast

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

            # Rename new dataset columns to old expected names
            self.df = self.df.rename(columns={
                "ideal_answer": "expected_answer",
                "difficulty": "level",
                "category": "domain",
                "source_type": "question_type"
            })

            # Add missing columns
            if "id" not in self.df.columns:
                self.df["id"] = range(1, len(self.df) + 1)

            if "subdomain" not in self.df.columns:
                self.df["subdomain"] = self.df["domain"]

            if "topic" not in self.df.columns:
                self.df["topic"] = self.df["domain"]

            if "difficulty_score" not in self.df.columns:
                self.df["difficulty_score"] = 1.0

            if "skills" not in self.df.columns:
                self.df["skills"] = self.df["keywords"]

            if "time_limit_sec" not in self.df.columns:
                self.df["time_limit_sec"] = 120

            # Parse lists
            if "keywords" in self.df.columns:
                self.df["keywords"] = self.df["keywords"].apply(self._parse_list)

            if "skills" in self.df.columns:
                self.df["skills"] = self.df["skills"].apply(self._parse_list)

            print(f"✓ Dataset loaded: {len(self.df)} questions")

        except Exception as e:
            print(f"✗ Error loading dataset: {e}")
            raise
    
    def _parse_list(self, value):
        """Parse string representation of list to actual list"""
        if pd.isna(value):
            return []
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            try:
                # Try to parse as Python literal
                return ast.literal_eval(value)
            except:
                # If fails, split by comma
                return [item.strip() for item in value.split(',') if item.strip()]
        return []
    
    def get_all_roles(self) -> List[str]:
        """Get unique roles from dataset"""
        return sorted(self.df['role'].unique().tolist())
    
    def get_all_levels(self) -> List[str]:
        """Get unique difficulty levels"""
        return sorted(self.df['level'].unique().tolist())
    
    def get_all_domains(self) -> List[str]:
        """Get unique domains"""
        return sorted(self.df['domain'].unique().tolist())
    
    def filter_questions(self, role: str = None, level: str = None, 
                        domain: str = None, question_type: str = None,
                        limit: int = 10) -> List[Question]:
        """Filter questions based on criteria"""
        filtered_df = self.df.copy()
        
        if role:
            filtered_df = filtered_df[filtered_df['role'] == role]
        if level:
            filtered_df = filtered_df[filtered_df['level'] == level]
        if domain:
            filtered_df = filtered_df[filtered_df['domain'] == domain]
        if question_type:
            filtered_df = filtered_df[filtered_df['question_type'] == question_type]
        
        # Randomly sample questions
        if len(filtered_df) > limit:
            filtered_df = filtered_df.sample(n=limit)
        
        # Convert to Question objects
        questions = []
        for _, row in filtered_df.iterrows():
            questions.append(Question(
                id=int(row['id']),
                role=str(row['role']),
                domain=str(row['domain']),
                subdomain=str(row['subdomain']),
                topic=str(row['topic']),
                level=str(row['level']),
                difficulty_score=float(row['difficulty_score']),
                question_type=str(row['question_type']),
                question=str(row['question']),
                expected_answer=str(row['expected_answer']),
                keywords=row['keywords'],
                skills=row['skills'],
                time_limit_sec=int(row['time_limit_sec'])
            ))
        
        return questions
    
    def get_question_by_id(self, question_id: int) -> Question:
        """Get a specific question by ID"""
        row = self.df[self.df['id'] == question_id].iloc[0]
        return Question(
            id=int(row['id']),
            role=str(row['role']),
            domain=str(row['domain']),
            subdomain=str(row['subdomain']),
            topic=str(row['topic']),
            level=str(row['level']),
            difficulty_score=float(row['difficulty_score']),
            question_type=str(row['question_type']),
            question=str(row['question']),
            expected_answer=str(row['expected_answer']),
            keywords=row['keywords'],
            skills=row['skills'],
            time_limit_sec=int(row['time_limit_sec'])
        )
    
    def get_stats(self) -> Dict:
        """Get dataset statistics"""
        return {
            "total_questions": len(self.df),
            "roles": self.get_all_roles(),
            "levels": self.get_all_levels(),
            "domains": self.get_all_domains(),
            "question_types": self.df['question_type'].unique().tolist()
        }
