# Expense Tracker — Stateful Backend Engine

A lightweight, high-precision financial backend engine built in Python. This project demonstrates the core fundamentals of backend engineering, shifting away from simple arithmetic scripts to a **state-preserving infrastructure** with an integrated fault-tolerant protective layer.

Developed as part of the **DecodeLabs Industrial Training Program (Project 2, Batch: 2026)**.

---

## 🏗️ Architectural Overview (The IPO Model)

This engine strictly implements the standard **Input-Process-Output** pipeline to process real-time financial data with absolute precision:

1. **📥 Input (The Gatekeeper):** Captures multi-format text entries from the user stream and leverages a transformation mechanism (`float()`) to compile continuous data entries into numerical streams.
2. **⚙️ Process (The Digital Poka-Yoke):** Implements a defensive coding layer that shields the application from runtime exceptions. If an invalid format or unexpected string value (e.g., `"coffee"`) enters the conveyor belt, it is intercepted smoothly without halting system operations.
3. **📤 Output (Refined Reality):** Decouples internal arithmetic state logic from presentation, projecting a cleanly formatted, localized financial dashboard string back to the console user.

---

## 🛠️ Code Blueprint

The entire application maps dense software engineering paradigms into a clean **14-line script**:

```python
total = 0                                         # Memory cache initialization (Prevents amnesia)

while True:                                       # Continuous audit loop
    new_expense = input("Enter the Value: ")       # Raw input stream capture
    if new_expense.lower() == "quit":              # Case-insensitive sentinel value check
        print(f"\nFINAL TOTAL: ${total:.2f}")       # Decoupled refined dashboard view
        break                                     # Graceful system kill-switch halt

    try:                                          # Protective shield initialization
        total += float(new_expense)                # Data transformation & ledger accumulation
        print(f"The total now is: {total}")       # Real-time transaction feedback
    except ValueError:                            # Digital Poka-Yoke barrier intercept
        print("Invalid Data")                     # Fault-tolerant rollover execution
```
