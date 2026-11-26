# Tutorial 1 – Movie Theater Admission Policy

## Scenario
A person is allowed to enter the movie theater if:
- they are **13 years old or older**, **OR**
- they are **accompanied by an adult**,
- **AND** they **have a valid ticket**.

Rule as a Boolean expression:

```
allowed = (age >= 13 OR accompanied_by_adult) AND has_valid_ticket
```

---

## 1. Identify the Components

### 1.1 Inputs
| Input | Type | Example |
|---|---|---|
| `age` | integer | 12 |
| `accompanied_by_adult` | Boolean (Yes/No) | Yes |
| `has_valid_ticket` | Boolean (Yes/No) | Yes |

### 1.2 Process
1. Check whether the age is 13 or above → condition **A**.
2. Check whether the person is accompanied by an adult → condition **B**.
3. Check whether the person has a valid ticket → condition **C**.
4. Combine them: `(A OR B) AND C`.
5. If the result is True, allow entry. Otherwise, deny entry.

### 1.3 Output
A message: **"Entry Allowed"** or **"Entry Denied"**.

---

## 2. Design the Algorithm

### 2.1 Diagram (Flowchart)

```mermaid
flowchart TD
    S([Start]) --> I[/Input age, accompanied, ticket/]
    I --> T{Valid ticket?}
    T -- No --> D[/Entry Denied/]
    T -- Yes --> A{age >= 13?}
    A -- Yes --> OK[/Entry Allowed/]
    A -- No --> B{Accompanied by adult?}
    B -- Yes --> OK
    B -- No --> D
    OK --> E([End])
    D --> E
```

> If GitHub does not render the diagram, redraw it in draw.io / Canva using the same shapes:
> oval = Start/End, parallelogram = Input/Output, diamond = Decision.

### 2.2 Truth Table
A = age ≥ 13, B = accompanied by adult, C = valid ticket (T = True, F = False)

| A (age ≥ 13) | B (with adult) | C (valid ticket) | A OR B | (A OR B) AND C | Result |
|:-:|:-:|:-:|:-:|:-:|:-:|
| F | F | F | F | F | Denied |
| F | F | T | F | F | Denied |
| F | T | F | T | F | Denied |
| F | T | T | T | **T** | **Allowed** |
| T | F | F | T | F | Denied |
| T | F | T | T | **T** | **Allowed** |
| T | T | F | T | F | Denied |
| T | T | T | T | **T** | **Allowed** |

Only 3 out of 8 cases allow entry, and every one of them has a valid ticket.

### 2.3 Algorithm (Step-by-Step Solution)
1. Start.
2. Get the person's age.
3. Ask whether the person is accompanied by an adult (Yes/No).
4. Ask whether the person has a valid ticket (Yes/No).
5. If the person does **not** have a valid ticket, display "Entry Denied" and go to step 8.
6. If age is 13 or more, **or** the person is accompanied by an adult, display "Entry Allowed".
7. Otherwise, display "Entry Denied".
8. End.

### 2.4 Pseudocode
```
START
    INPUT age
    INPUT accompanied_by_adult      // Yes or No
    INPUT has_valid_ticket          // Yes or No

    IF (age >= 13 OR accompanied_by_adult = Yes) AND has_valid_ticket = Yes THEN
        DISPLAY "Entry Allowed"
    ELSE
        DISPLAY "Entry Denied"
    ENDIF
END
```

Python version (optional):
```python
age = int(input("Enter age: "))
accompanied = input("Accompanied by an adult? (Y/N): ").upper() == "Y"
ticket = input("Valid ticket? (Y/N): ").upper() == "Y"

if (age >= 13 or accompanied) and ticket:
    print("Entry Allowed")
else:
    print("Entry Denied")
```

---

## 3. Evaluate Expression

### 3.1 Test with Input Samples
| # | Age | With adult | Valid ticket | (age ≥ 13 OR adult) AND ticket | Output |
|---|---|---|---|---|---|
| 1 | 15 | No | Yes | (T OR F) AND T = **T** | Entry Allowed |
| 2 | 10 | Yes | Yes | (F OR T) AND T = **T** | Entry Allowed |
| 3 | 10 | No | Yes | (F OR F) AND T = **F** | Entry Denied |
| 4 | 20 | Yes | No | (T OR T) AND F = **F** | Entry Denied |
| 5 | 13 | No | Yes | (T OR F) AND T = **T** | Entry Allowed (13 counts as "13 or older") |
| 6 | 12 | No | No | (F OR F) AND F = **F** | Entry Denied |

---

## 4. Update Files Using Git
```bash
git status
git add tutorial_1/w2_tutorial.md
git commit -m "Tutorial 1: movie theater admission algorithm"
git push
```
