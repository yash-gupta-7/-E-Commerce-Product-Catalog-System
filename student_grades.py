from typing import Dict, Any, List
from collections import defaultdict

def analyze_student_grades(sem1: Dict[str, float], sem2: Dict[str, float]) -> Dict[str, Any]:
    """
    Produces a merged report of a student's grades from two different semesters.
    Calculates combined GPA, grade trend (improving/declining/stable) based on common subjects,
    and identifies the subjects common to both semesters.
    
    Args:
        sem1 (Dict[str, float]): Dictionary mapping subject names to grades for semester 1.
        sem2 (Dict[str, float]): Dictionary mapping subject names to grades for semester 2.
        
    Returns:
        Dict[str, Any]: A dictionary containing:
            - combined_gpa (float): Average of all grades across both semesters.
            - trend (str): 'improving', 'declining', 'stable', or 'insufficient data' 
                           based on average grade difference in common subjects.
            - common_subjects (List[str]): List of subjects taken in both semesters.
            - subject_history (Dict[str, List[float]]): A mapping of all subjects to their grades.
    """
    # 1. Provide safe defaults for empty inputs
    if not isinstance(sem1, dict):
        sem1 = {}
    if not isinstance(sem2, dict):
        sem2 = {}
        
    # 2. Identify common subjects using set intersection
    common_subjects = list(set(sem1.keys()) & set(sem2.keys()))
    
    # 3. Group grades securely using defaultdict(list)
    subject_history = defaultdict(list)
    for subject, grade in sem1.items():
        subject_history[subject].append(grade)
    for subject, grade in sem2.items():
        subject_history[subject].append(grade)
        
    # 4. Calculate Combined GPA
    all_grades = [grade for grades in subject_history.values() for grade in grades]
    combined_gpa = sum(all_grades) / len(all_grades) if all_grades else 0.0
    
    # 5. Determine Trend (comparing only subjects present in both semesters to be fair)
    # Using list comprehensions and .get() for safe, pythonic access
    if common_subjects:
        sem1_common_avg = sum(sem1.get(subj, 0.0) for subj in common_subjects) / len(common_subjects)
        sem2_common_avg = sum(sem2.get(subj, 0.0) for subj in common_subjects) / len(common_subjects)
        
        # Determine improvement trend using a standard epsilon to handle float comparisons
        diff = sem2_common_avg - sem1_common_avg
        if diff > 0.01:
            trend = 'improving'
        elif diff < -0.01:
            trend = 'declining'
        else:
            trend = 'stable'
    else:
        trend = 'insufficient data (no common subjects)'
        
    return {
        'combined_gpa': round(combined_gpa, 2),
        'trend': trend,
        'common_subjects': sorted(common_subjects),
        'subject_history': dict(subject_history)
    }

if __name__ == "__main__":
    import pprint
    
    sem1_grades = {'Math': 3.5, 'Physics': 3.0, 'History': 3.8}
    sem2_grades = {'Math': 3.8, 'Physics': 2.8, 'Biology': 4.0}
    
    print("--- Semester 1 Grades ---")
    pprint.pprint(sem1_grades)
    
    print("\n--- Semester 2 Grades ---")
    pprint.pprint(sem2_grades)
    
    print("\n--- Merged Report Analysis ---")
    report = analyze_student_grades(sem1_grades, sem2_grades)
    pprint.pprint(report)
