import streamlit as st
import os
import json
from datetime import datetime
from typing import Dict, List

st.set_page_config(page_title="AI Financial Advisor", page_icon="💰", layout="wide")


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

    def analyze_budget(self) -> str:
        monthly_net = self.profile.income - self.profile.expenses
        savings_rate = (
            (self.profile.savings / self.profile.income * 100)
            if self.profile.income > 0
            else 0
        )

        analysis = []
        analysis.append("### 📊 BUDGET ANALYSIS")
        analysis.append(f"**Monthly Income:** ${self.profile.income:,.2f}")
        analysis.append(f"**Monthly Expenses:** ${self.profile.expenses:,.2f}")
        analysis.append(f"**Net Monthly:** ${monthly_net:,.2f}")
        analysis.append(f"**Savings Rate:** {savings_rate:.1f}%")

        if savings_rate < 10:
            analysis.append(
                "\n⚠️ **Warning:** Savings rate below 10%. Consider reducing expenses."
            )
        elif savings_rate >= 20:
            analysis.append("\n✅ **Great!** Savings rate above 20% is excellent.")

        if self.profile.emergency_fund < self.profile.expenses * 3:
            analysis.append(
                "\n⚠️ **Warning:** Emergency fund below 3 months of expenses."
            )

        return "\n".join(analysis)

    def analyze_debt(self) -> str:
        analysis = []
        analysis.append("### 💳 DEBT ANALYSIS")
        analysis.append(f"**Total Debts:** ${self.profile.debts:,.2f}")

        debt_to_income = (
            (self.profile.debts / self.profile.income * 100)
            if self.profile.income > 0
            else 0
        )

        if debt_to_income > 36:
            analysis.append(
                "\n⚠️ **Warning:** Debt-to-income ratio above 36%. Consider debt reduction strategies."
            )
        else:
            analysis.append("\n✅ **Debt-to-income ratio is manageable.**")

        analysis.append("\n#### Debt Payoff Strategies")
        analysis.append(
            "1. **Avalanche Method:** Pay highest interest debt first (saves most money)"
        )
        analysis.append(
            "2. **Snowball Method:** Pay smallest balances first (psychological wins)"
        )
        analysis.append("3. **Balance Transfer:** Consider 0% APR transfer cards")

        return "\n".join(analysis)

    def analyze_investments(self) -> str:
        analysis = []
        analysis.append("### 📈 INVESTMENT ANALYSIS")
        analysis.append(f"**Current Investments:** ${self.profile.investments:,.2f}")
        analysis.append(f"**Risk Tolerance:** {self.profile.risk_tolerance}")

        allocation = self._get_recommended_allocation()
        analysis.append(
            f"\n#### Recommended Asset Allocation ({self.profile.risk_tolerance})"
        )
        for asset, percent in allocation.items():
            analysis.append(f"- **{asset}:** {percent}%")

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
            return "### 🎯 FINANCIAL GOALS\nNo financial goals set. Consider setting short-term and long-term goals."

        analysis = ["### 🎯 FINANCIAL GOALS"]
        for i, goal in enumerate(self.profile.goals, 1):
            name = goal.get("name", "Goal")
            amount = goal.get("amount", 0)
            deadline = goal.get("deadline", "N/A")
            analysis.append(f"{i}. **{name}:** ${amount:,.2f} by {deadline}")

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

        advice = ["### 🛡️ EMERGENCY FUND ADVICE"]
        advice.append(f"**Target:** 6 months expenses = ${target:,.2f}")
        advice.append(f"**Current:** ${current:,.2f} ({percent:.1f}%)")

        if percent < 100:
            advice.append("\n⚠️ **Priority:** Build emergency fund before investing.")
            advice.append("**Tip:** Automate transfers to separate savings account.")

        return "\n".join(advice)

    def _retirement_advice(self) -> str:
        advice = ["### 🏖️ RETIREMENT ADVICE"]

        if self.profile.income > 0:
            advice.append(
                f"**401(k) Match:** Contribute enough to get full employer match (FREE MONEY)"
            )
            advice.append(f"**Roth IRA:** Consider if in lower tax bracket now")
            advice.append(f"**Traditional IRA:** Consider if in higher tax bracket now")

        advice.append("\n#### General Guidelines")
        advice.append("- Save 15% of income for retirement")
        advice.append("- Target 10x salary by age 67")
        advice.append("- Diversify across asset classes")

        return "\n".join(advice)

    def _savings_advice(self) -> str:
        advice = ["### 💰 SAVINGS STRATEGIES"]
        advice.append("1. **Pay yourself first** - automate savings")
        advice.append("2. **50/30/20 rule:** 50% needs, 30% wants, 20% savings")
        advice.append("3. **Track expenses** with apps like Mint or YNAB")
        advice.append("4. **Cut unnecessary subscriptions**")
        advice.append("5. **Use coupons and cashback apps**")

        return "\n".join(advice)

    def _general_advice(self) -> str:
        return """### 🗺️ PERSONALIZED FINANCIAL ROADMAP

**1. START:** Build 3-6 month emergency fund
**2. DEBT:** Pay off high-interest debt (credit cards)
**3. INVEST:** Max out employer 401(k) match
**4. SAVE:** Build to 6-month emergency fund
**5. DEBT:** Pay off student loans, car loans
**6. INVEST:** Max out Roth IRA
**7. INVEST:** Save for other goals (house, wedding)
**8. BUILD:** Continue investing for retirement

> 💡 **Remember:** Consistency beats intensity. Small regular contributions compound over time!

*Type a topic for specific advice: budget, debt, investments, goals, emergency, retirement, or savings.*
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

    def remove_goal(self, index: int):
        if 0 <= index < len(self.profile.goals):
            goal = self.profile.goals.pop(index)
            self.profile.save()
            return f"Goal removed: {goal.get('name', 'Goal')}"
        return "Invalid goal index"

    def show_profile(self) -> dict:
        p = self.profile
        return {
            "income": p.income,
            "expenses": p.expenses,
            "savings": p.savings,
            "investments": p.investments,
            "debts": p.debts,
            "emergency_fund": p.emergency_fund,
            "risk_tolerance": p.risk_tolerance,
            "goals": p.goals,
        }


if "advisor" not in st.session_state:
    st.session_state.advisor = FinancialAdvisor()
    st.session_state.chat_history = []

advisor = st.session_state.advisor


st.title("💰 AI Personal Financial Advisor")
st.markdown("Your AI-powered assistant for financial planning and advice")


with st.sidebar:
    st.header("⚙️ Profile Settings")

    income = st.number_input(
        "Monthly Income ($)", value=advisor.profile.income, min_value=0.0, step=100.0
    )
    expenses = st.number_input(
        "Monthly Expenses ($)",
        value=advisor.profile.expenses,
        min_value=0.0,
        step=100.0,
    )
    savings = st.number_input(
        "Current Savings ($)", value=advisor.profile.savings, min_value=0.0, step=100.0
    )
    investments = st.number_input(
        "Current Investments ($)",
        value=advisor.profile.investments,
        min_value=0.0,
        step=100.0,
    )
    debts = st.number_input(
        "Total Debts ($)", value=advisor.profile.debts, min_value=0.0, step=100.0
    )
    emergency_fund = st.number_input(
        "Emergency Fund ($)",
        value=advisor.profile.emergency_fund,
        min_value=0.0,
        step=100.0,
    )
    risk_tolerance = st.selectbox(
        "Risk Tolerance",
        ["conservative", "moderate", "aggressive"],
        index=["conservative", "moderate", "aggressive"].index(
            advisor.profile.risk_tolerance
        ),
    )

    if st.button("💾 Save Profile"):
        advisor.profile.income = income
        advisor.profile.expenses = expenses
        advisor.profile.savings = savings
        advisor.profile.investments = investments
        advisor.profile.debts = debts
        advisor.profile.emergency_fund = emergency_fund
        advisor.profile.risk_tolerance = risk_tolerance
        advisor.profile.save()
        st.success("Profile saved!")
        st.rerun()

    st.divider()

    st.subheader("🎯 Add Financial Goal")
    goal_name = st.text_input("Goal Name")
    goal_amount = st.number_input("Goal Amount ($)", min_value=0.0, step=100.0)
    goal_deadline = st.text_input("Deadline (e.g., 2027)")

    if st.button("➕ Add Goal"):
        if goal_name and goal_amount > 0:
            advisor.add_goal(goal_name, goal_amount, goal_deadline)
            st.success(f"Goal added: {goal_name}")
            st.rerun()

    if advisor.profile.goals:
        st.subheader("🗑️ Remove Goals")
        for i, goal in enumerate(advisor.profile.goals):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.text(f"{i + 1}. {goal.get('name')} - ${goal.get('amount', 0):,.2f}")
            with col2:
                if st.button("❌", key=f"goal_{i}"):
                    advisor.remove_goal(i)
                    st.rerun()


tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "📊 Dashboard", "📈 Analysis", "❓ Help"])

with tab1:
    st.subheader("Chat with Your Financial Advisor")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input(
        "Ask about budget, debt, investments, goals, emergency fund, retirement, or savings..."
    ):
        st.session_state.chat_history.append({"role": "user", "content": prompt})

        response = advisor.get_advice(prompt)
        st.session_state.chat_history.append({"role": "assistant", "content": response})

        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            st.markdown(response)

with tab2:
    profile = advisor.show_profile()

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Monthly Income", f"${profile['income']:,.2f}")
    with col2:
        st.metric("Monthly Expenses", f"${profile['expenses']:,.2f}")
    with col3:
        net = profile["income"] - profile["expenses"]
        st.metric("Net Monthly", f"${net:,.2f}")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Savings", f"${profile['savings']:,.2f}")
    with col2:
        st.metric("Investments", f"${profile['investments']:,.2f}")
    with col3:
        st.metric("Debts", f"${profile['debts']:,.2f}")
    with col4:
        st.metric("Emergency Fund", f"${profile['emergency_fund']:,.2f}")

    if profile["income"] > 0:
        savings_rate = (profile["savings"] / profile["income"]) * 100
        st.progress(min(savings_rate / 100, 1.0))
        st.caption(f"Savings Rate: {savings_rate:.1f}%")

    if profile["goals"]:
        st.subheader("🎯 Your Financial Goals")
        for goal in profile["goals"]:
            st.markdown(
                f"- **{goal.get('name')}**: ${goal.get('amount', 0):,.2f} by {goal.get('deadline', 'N/A')}"
            )

with tab3:
    st.markdown(advisor.analyze_budget())
    st.markdown(advisor.analyze_debt())
    st.markdown(advisor.analyze_investments())
    st.markdown(advisor.analyze_goals())

with tab4:
    st.markdown("""
    ### 💡 How to Use
    
    1. **Set up your profile** in the sidebar
    2. **Ask questions** in the chat - try:
       - "budget" - Get budget analysis
       - "debt" - Get debt advice
       - "investments" - Get investment recommendations
       - "goals" - See your goals
       - "emergency" - Emergency fund advice
       - "retirement" - Retirement planning
       - "savings" - Savings strategies
    
    3. **Track progress** in the Dashboard tab
    4. **Get full analysis** in the Analysis tab
    
    ### ⚠️ Disclaimer
    This is for educational purposes only. Consult a qualified financial advisor for personalized advice.
    """)
