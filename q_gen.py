import os
import google.generativeai as genai
from dotenv import load_dotenv
import docx

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Please set GEMINI_API_KEY in your .env file.")

# Configure Gemini
genai.configure(api_key=api_key)

# Base questions
base_questions = """
1. Each student at Central Middle School wears a uniform consisting of 1 shirt and 1 pair of pants. The table shows the colors available for each item of clothing. How many different uniforms are possible?

## Uniform Choices

| Shirt Color | Pants Color |
| :---: | :---: |
| Tan | Black |
| Red | Khaki |
| White | Navy |
| Yellow |  |

(A) Three
(B) Four
(C) Seven
(D) Ten
(E) Twelve

2. The top view of a rectangular package of 6 tightly packed balls is shown. If each ball has a radius of 2 centimeters, which of the following are closest to the dimensions, in centimeters, of the rectangular package?
![](https://cdn.mathpix.com/cropped/2025_07_31_dc2e3d22c70b1617b86dg-33.jpg?height=451&width=307&top_left_y=1130&top_left_x=280)
(A) $2 \times 3 \times 6$
(B) $4 \times 6 \times 6$
(C) $2 \times 4 \times 6$
(D) $4 \times 8 \times 12$
(E) $6 \times 8 \times 12$
"""

# Curriculum list
curriculum_list = """
Quantitative Math
  Problem Solving
    Numbers and Operations
    Algebra
    Geometry
    Problem Solving
    Probability and Statistics
    Data Analysis
Quantitative Math
  Algebra
    Algebraic Word Problems
    Interpreting Variables
    Polynomial Expressions (FOIL/Factoring)
    Rational Expressions
    Exponential Expressions (Product rule, negative exponents)
    Quadratic Equations & Functions (Finding roots/solutions, graphing)
    Functions Operations
Quantitative Math
  Geometry and Measurement
    Area & Volume
    Perimeter
    Lines, Angles, & Triangles
    Right Triangles & Trigonometry
    Circles (Area, circumference)
    Coordinate Geometry
    Slope
    Transformations (Dilating a shape)
    Parallel & Perpendicular Lines
    Solid Figures (Volume of Cubes)
Quantitative Math
  Numbers and Operations
    Basic Number Theory
    Prime & Composite Numbers
    Rational Numbers
    Order of Operations
    Estimation
    Fractions, Decimals, & Percents
    Sequences & Series
    Computation with Whole Numbers
    Operations with Negatives
Quantitative Math
  Data Analysis & Probability
    Interpretation of Tables & Graphs
    Trends & Inferences
    Probability (Basic, Compound Events)
    Mean, Median, Mode, & Range
    Weighted Averages
    Counting & Arrangement Problems
Quantitative Math
  Reasoning
    Word Problems
"""

# Instructions
instructions = f"""
You are an educational content generator.

You will be given:
- A list of base math questions.
- A complete curriculum list with Subject → Unit → Topic hierarchy.

Base Questions:
{base_questions}

Curriculum:
{curriculum_list}

For EACH base question:
1. **Step 1: Classification (MANDATORY)**
    - Classify the base questions into exactly one Subject, one Unit, and one Topic from the given curriculum list only.
    - Copy them exactly as written in the curriculum list — no rewording or capitalization changes.
    - Compare the question’s concept to **all possible topics in the curriculum list** before choosing.
    - Choose the **most specific** topic that fully covers the question’s skill tested.
    - Internally note: "MATCHED: Subject → Unit → Topic" to guide yourself, but do NOT include this in the final output.

2. **Step 2: New Question Generation**
    - Create ONE new math question of strictly the same classification (Subject, Unit, Topic) as identified in Step 1, mention the subject, unit, and topic in the question exactly as written in curriculum list.
    - Match the difficulty level and style of the base question.
    - Ensure the question is **fresh, original and unique**:
        - Do NOT reuse the same names, numbers, or context from the base question.
        - Change the scenario completely while keeping the skill tested the same.
        - Avoid copying sentence structure from the base question.
    - If the base question has an image, replace it with an image placeholder in the form: [IMAGE: short description of image].
    - After generating the question, internally generate the logically correct answer and place the correct answer as the third option, marked with @@option.

3. **Step 3: Answer Consistency Check**
    - Explain the answer with proper explanation using values.
    - Explain the correct answer with correct values and it should be logically correct.
    - The answer generated for @@option and the answer from the explaination should match logically. No approximation.
    - Check that:
        1. The step-by-step solution leads exactly to the value in @@option.
        2. All distractors are unique and incorrect.
        3. Subject → Unit → Topic match the curriculum exactly.

Follow EXACTLY this Question Output Format:

@title Assessment title (can be a meaningful name according to the question)
@description assessment description
@question Write your question here
@instruction Write instruction here
@difficulty easy,moderate,hard
@Order Question number
@option wrong answer 1
@option wrong answer 2
@@option correct answer
@option wrong answer 3
@explanation Write detailed step-by-step explanation that matches the correct answer exactly.
@subject Write subject of the question here
@unit Write unit of the subject
@topic Write topic of the question
@plusmarks 1


Rules:
- ALWAYS place the correct answer as the **third** option, marked with @@option.
- The explanation must match the correct answer exactly — regenerate if mismatched.
- Do not use any approximation in explanation.
- Wrong answers must be reasonable distractors.
- Preserve LaTeX formatting for math expressions.
- Use Subject, Unit and Topic strictly from the curriculum list, exactly as written.
- Choose the most specific topic possible.
- Output ONLY the questions in the given format, no extra text.
- Strictly follow the format and do not add any extra text.
"""

# Call Gemini
model = genai.GenerativeModel("gemini-2.5-pro")
response = model.generate_content(instructions)

# Save output
output_text = response.text.strip()
with open("new_questions.txt", "w", encoding="utf-8") as f:
    f.write(output_text)

print("Questions generated and saved to new_questions.txt")

# Create a new Document
doc = docx.Document()
    # Add the generated text as a paragraph
doc.add_paragraph(output_text)
    # Save the document
doc.save("new_questions.docx")
print("Successfully saved questions to new_questions.docx")
