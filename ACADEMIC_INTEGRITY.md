# ⚖️ Academic Integrity & Responsible Learning

This repository was created to serve as a pedagogical tool—designed to clarify, visualize, and teach the principles of Computer Graphics (CSE423, BRAC University). It is **not** a source of pre-written lab solutions to be copy-pasted for assignment submission.

---

## 🚫 The BRAC University Plagiarism Policy
BRAC University holds a strict stance on academic integrity. Submitting work that is not entirely your own is a violation of university regulations and can result in:
- An immediate grade of **F (Fail)** in the course.
- Referral to the **Academic Malpractice Committee**.
- Disciplinary action up to **expulsion** from the university.

### 🔍 How Copying is Caught (MOSS & AI Detectors)
Course instructors regularly use advanced tools to verify the authenticity of student work:
1. **MOSS (Measure Of Software Similarity):** A system developed by Stanford University that detects similarity between programs. It ignores changes in variable names, comment removal, and code formatting. If you copy code from this repo, MOSS will flag it immediately.
2. **AI-Detection & Syntax Analysis:** With the proliferation of LLMs and code generators, instructors use specialized tools to look for machine-generated patterns and advanced library APIs that are outside the scope of student labs.

---

## 💡 How to Use This Repo Responsibly
To learn computer graphics effectively without violating academic policies, adopt the **"Read-Understand-Close-Code"** method:

```mermaid
flowchart TD
    A[Read & Observe] -->|Study equations & play with web demos| B(Understand)
    B -->|Grasp the decision parameter & octant conversions| C[Close the Tab]
    C -->|Minimize the repository and reference code| D[Implement Independently]
    D -->|Write your own code on your IDE| E{Does it work?}
    E -->|No| F[Review your math / debug logs]
    E -->|Yes| G[Success & Real Learning!]
    F --> C
```

1. **Interact with the Web Demos:** Move the sliders, change the pixel grids, and understand how the algorithms make step-by-step decisions (e.g., how the decision variable $d$ changes in Bresenham).
2. **Study the Math:** Read the markdown explanations in the `/labs` directories and check the formulas in `CHEATSHEET.md`.
3. **Close the Reference:** When you write your Python scripts, close this repository. Write the code from scratch on your own machine.
4. **Debug Independently:** If your program doesn't work, trace it mathematically rather than looking back at the code.

---

## 📝 How to Cite This Repository
If you used this repository to understand a concept and want to credit it in your assignment (subject to your course instructor's policy), you can add a short comment block at the top of your python file:

```python
# ==============================================================================
# ACKNOWLEDGEMENT
# Concept and algorithm logic studied from the CSE423 Interactive Learning Hub:
# URL: https://github.com/your-username/cse423-computer-graphics
# (Used for conceptual reference only; implementation is my own)
# ==============================================================================
```

---

## ⚖️ Liability Disclaimer
The repository owner and contributors are not responsible for any academic disciplinary actions, grade penalties, or failures resulting from the misuse of these materials. Every student is responsible for their own academic conduct.
