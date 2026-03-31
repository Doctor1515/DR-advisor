import os
import json
from datetime import datetime
from typing import Dict, List, Optional


class FinancialProfile:
    def __init__(self):
        self.income = 0.0
        self.expenses = 0.0
        self.savings = 0.0
        self.investments = 0.0
        self.debts = 0.0
        self.assets = {}
        self.goals = []
        self.risk_tolerance = "moderate"
        self.emergency_fund = 0.0

    def to_dict(self) -> dict:
        return {
            "income": self.income,
            "expenses": self.expenses,
            "savings": self.savings,
            "investments": self.investments,
            "debts": self.debts,
            "assets": self.assets,
            "goals": self.goals,
            "risk_tolerance": self.risk_tolerance,
            "emergency_fund": self.emergency_fund,
        }

    def save(self, filepath: str = "profile.json"):
        with open(filepath, "w") as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def load(cls, filepath: str = "profile.json") -> "FinancialProfile":
        if not os.path.exists(filepath):
            return cls()
        with open(filepath, "r") as f:
            data = json.load(f)
        profile = cls()
        profile.income = data.get("income", 0.0)
        profile.expenses = data.get("expenses", 0.0)
        profile.savings = data.get("savings", 0.0)
        profile.investments = data.get("investments", 0.0)
        profile.debts = data.get("debts", 0.0)
        profile.assets = data.get("assets", {})
        profile.goals = data.get("goals", [])
        profile.risk_tolerance = data.get("risk_tolerance", "moderate")
        profile.emergency_fund = data.get("emergency_fund", 0.0)
        return profile


class FinancialAdvisor:
    def __init__(self):
        self.profile = FinancialProfile.load()
        self.conversation_history = []

    def analyze_budget(self) -> str:
        monthly_net = self.profile.income - self.profile.expenses
        savings_rate = (
            (self.profile.savings / self.profile.income * 100)
            if self.profile.income > 0
            else 0
        )

        analysis = []
        analysis.append("=== BUDGET ANALYSIS ===")
        analysis.append(f"Monthly Income: ${self.profile.income:,.2f}")
        analysis.append(f"Monthly Expenses: ${self.profile.expenses:,.2f}")
        analysis.append(f"Net Monthly: ${monthly_net:,.2f}")
        analysis.append(f"Savings Rate: {savings_rate:.1f}%")

        if savings_rate < 10:
            analysis.append(
                "\n⚠️ Warning: Savings rate below 10%. Consider reducing expenses."
            )
        elif savings_rate >= 20:
            analysis.append("\n✅ Great! Savings rate above 20% is excellent.")

        if self.profile.emergency_fund < self.profile.expenses * 3:
            analysis.append("\n⚠️ Warning: Emergency fund below 3 months of expenses.")

        return "\n".join(analysis)

    def analyze_debt(self) -> str:
        analysis = []
        analysis.append("=== DEBT ANALYSIS ===")
        analysis.append(f"Total Debts: ${self.profile.debts:,.2f}")

        debt_to_income = (
            (self.profile.debts / self.profile.income * 100)
            if self.profile.income > 0
            else 0
        )

        if debt_to_income > 36:
            analysis.append(
                "\n⚠️ Warning: Debt-to-income ratio above 36%. Consider debt reduction strategies."
            )
        else:
            analysis.append("\n✅ Debt-to-income ratio is manageable.")

        analysis.append("\n--- Debt Payoff Strategies ---")
        analysis.append(
            "1. Avalanche Method: Pay highest interest debt first (saves most money)"
        )
        analysis.append(
            "2. Snowball Method: Pay smallest balances first (psychological wins)"
        )
        analysis.append("3. Balance Transfer: Consider 0% APR transfer cards")

        return "\n".join(analysis)

    def analyze_investments(self) -> str:
        analysis = []
        analysis.append("=== INVESTMENT ANALYSIS ===")
        analysis.append(f"Current Investments: ${self.profile.investments:,.2f}")
        analysis.append(f"Risk Tolerance: {self.profile.risk_tolerance}")

        allocation = self._get_recommended_allocation()
        analysis.append(
            f"\n--- Recommended Asset Allocation ({self.profile.risk_tolerance}) ---"
        )
        for asset, percent in allocation.items():
            analysis.append(f"  {asset}: {percent}%")

        return "\n".join(analysis)

    def _get_recommended_allocation(self) -> Dict[str, int]:
        allocations = {
            "conservative": {"Bonds": 60, "Stocks": 20, "Cash": 20},
            "moderate": {"Bonds": 30, "Stocks": 50, "Cash": 20},
            "aggressive": {"Bonds": 10, "Stocks": 80, "Cash": 10},
        }
        return allocations.get(self.profile.risk_tolerance, allocations["moderate"])

    def analyze_goals(self) -> str:
        if not self.profile.goals:
            return "=== GOALS ===\nNo financial goals set. Consider setting short-term and long-term goals."

        analysis = ["=== FINANCIAL GOALS ==="]
        for i, goal in enumerate(self.profile.goals, 1):
            analysis.append(
                f"{i}. {goal.get('name', 'Goal')}: ${goal.get('amount', 0):,.2f} by {goal.get('deadline', 'N/A')}"
            )

        return "\n".join(analysis)

    def get_advice(self, topic: str) -> str:
        topic = topic.lower()

        if "budget" in topic:
            return self.analyze_budget()
        elif "debt" in topic:
            return self.analyze_debt()
        elif "invest" in topic:
            return self.analyze_investments()
        elif "goal" in topic:
            return self.analyze_goals()
        elif "emergency" in topic:
            return self._emergency_fund_advice()
        elif "retire" in topic:
            return self._retirement_advice()
        elif "save" in topic:
            return self._savings_advice()
        else:
            return self._general_advice()

    def _emergency_fund_advice(self) -> str:
        target = self.profile.expenses * 6
        current = self.profile.emergency_fund
        percent = (current / target * 100) if target > 0 else 0

        advice = ["=== EMERGENCY FUND ADVICE ==="]
        advice.append(f"Target: 6 months expenses = ${target:,.2f}")
        advice.append(f"Current: ${current:,.2f} ({percent:.1f}%)")

        if percent < 100:
            advice.append("\nPriority: Build emergency fund before investing.")
            advice.append("Tip: Automate transfers to separate savings account.")

        return "\n".join(advice)

    def _retirement_advice(self) -> str:
        advice = ["=== RETIREMENT ADVICE ==="]

        if self.profile.income > 0:
            advice.append(
                f"401(k) Match: Contribute enough to get full employer match (FREE MONEY)"
            )
            advice.append(f"Roth IRA: Consider if in lower tax bracket now")
            advice.append(f"Traditional IRA: Consider if in higher tax bracket now")

        advice.append("\n--- General Guidelines ---")
        advice.append("• Save 15% of income for retirement")
        advice.append("• Target 10x salary by age 67")
        advice.append("• Diversify across asset classes")

        return "\n".join(advice)

    def _savings_advice(self) -> str:
        advice = ["=== SAVINGS STRATEGIES ==="]
        advice.append("1. Pay yourself first - automate savings")
        advice.append("2. Use the 50/30/20 rule: 50% needs, 30% wants, 20% savings")
        advice.append("3. Track expenses with apps like Mint or YNAB")
        advice.append("4. Cut unnecessary subscriptions")
        advice.append("5. Use coupons and cashback apps")

        return "\n".join(advice)

    def _general_advice(self) -> str:
        return """=== PERSONALIZED FINANCIAL ROADMAP ===

1. START: Build 3-6 month emergency fund
2. DEBT: Pay off high-interest debt (credit cards)
3. INVEST: Max out employer 401(k) match
4. SAVE: Build to 6-month emergency fund
5. DEBT: Pay off student loans, car loans
6. INVEST: Max out Roth IRA
7. INVEST: Save for other goals (house, wedding)
8. BUILD: Continue investing for retirement

Remember: Consistency beats intensity. Small regular contributions compound over time!

Type a topic for specific advice: budget, debt, investments, goals, emergency, retirement, or savings.
"""

    def update_profile(self, field: str, value):
        if hasattr(self.profile, field):
            setattr(self.profile, field, value)
            self.profile.save()
            return f"Updated {field} to {value}"
        return f"Unknown field: {field}"

    def add_goal(self, name: str, amount: float, deadline: str):
        self.profile.goals.append(
            {"name": name, "amount": amount, "deadline": deadline}
        )
        self.profile.save()
        return f"Goal added: {name} - ${amount:,.2f} by {deadline}"

    def chat(self, user_input: str) -> str:
        self.conversation_history.append(f"User: {user_input}")

        user_input = user_input.lower().strip()

        if user_input in ["exit", "quit", "bye"]:
            self.conversation_history.append(
                "Assistant: Goodbye! Best of luck with your finances!"
            )
            return "Goodbye! Remember, the best time to start was yesterday. The second best time is today!"

        if user_input.startswith("update "):
            parts = user_input[7:].split(" ", 1)
            if len(parts) == 2:
                field, value = parts
                try:
                    value = float(value)
                except:
                    pass
                return self.update_profile(field, value)

        if user_input.startswith("add goal "):
            parts = user_input[9:].split(" ", 2)
            if len(parts) >= 3:
                name = parts[0]
                amount = float(parts[1])
                deadline = parts[2]
                return self.add_goal(name, amount, deadline)

        if user_input in ["help", "menu", "options"]:
            return self._help_menu()

        if user_input in ["profile", "my profile", "show profile"]:
            return self._show_profile()

        if user_input in ["analysis", "analyze", "full analysis"]:
            return self._full_analysis()

        response = self.get_advice(user_input)
        self.conversation_history.append(f"Assistant: {response[:200]}...")
        return response

    def _help_menu(self) -> str:
        return """=== AVAILABLE COMANDS ===

Profile Management:
  update income <amount>     - Set monthly income
  update expenses <amount>   - Set monthly expenses
  update savings <amount>    - Set current savings
  update investments <amount> - Set investment total
  update debts <amount>      - Set total debts
  update emergency_fund <amount> - Set emergency fund
  update risk_tolerance <level> - Set risk (conservative/moderate/aggressive)
  
Goals:
  add goal <name> <amount> <deadline> - Add a financial goal

Info & Analysis:
  profile         - View your financial profile
  analysis        - Get full financial analysis
  budget          - Budget advice
  debt            - Debt advice
  investments     - Investment advice
  goals           - Goals analysis
  emergency       - Emergency fund advice
  retirement      - Retirement planning
  savings         - Savings strategies
  
Other:
  help            - Show this menu
  exit            - Exit the chat

"""

    def _show_profile(self) -> str:
        p = self.profile
        return f"""=== YOUR FINANCIAL PROFILE ===

Income:       ${p.income:,.2f}/month
Expenses:      ${p.expenses:,.2f}/month
Savings:       ${p.savings:,.2f}
Investments:   ${p.investments:,.2f}
Debts:         ${p.debts:,.2f}
Emergency Fund: ${p.emergency_fund:,.2f}
Risk Tolerance: {p.risk_tolerance}

Goals: {len(p.goals)} goal(s) set
"""

    def _full_analysis(self) -> str:
        sections = [
            self.analyze_budget(),
            "\n" + self.analyze_debt(),
            "\n" + self.analyze_investments(),
            "\n" + self.analyze_goals(),
            "\n" + self._general_advice(),
        ]
        return "\n".join(sections)


def main():
    print("=" * 60)
    print("       AI PERSONAL FINANCIAL ADVISOR")
    print("=" * 60)
    print("\nWelcome! I'm your AI financial advisor.")
    print("Type 'help' for available commands or 'exit' to quit.\n")

    advisor = FinancialAdvisor()

    print(advisor._show_profile())
    print("\n" + "=" * 60)

    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue

            response = advisor.chat(user_input)
            print(f"\n{response}")

            if user_input.lower() in ["exit", "quit", "bye"]:
                break

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
