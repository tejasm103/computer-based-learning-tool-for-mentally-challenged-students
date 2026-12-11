# Database Schema

## Main Models

### User
Stores authentication and account role information.

### Category
Organises learning subjects.

### Subject
Stores subject information.

### LearningLevel
Stores learning difficulty levels.

### Chapter
Connects subjects with learning levels.

### Lesson
Stores individual lesson information.

### LessonContent
Stores text, images, audio and video references.

### StudentLessonProgress
Tracks student lesson completion.

### GameResult
Stores game performance, points and stars.

### Quiz
Stores quiz information.

### QuizQuestion
Stores questions and answer options.

### QuizResult
Stores completed quiz results.

### Assignment
Stores assignment information.

### AssignmentSubmission
Stores student answers and teacher feedback.

## Relationships
Subject -> Chapter -> Lesson -> LessonContent

User -> StudentLessonProgress

User -> GameResult

Quiz -> QuizQuestion

User -> QuizResult

Assignment -> AssignmentSubmission

Refer to Django models.py for exact fields and constraints.
