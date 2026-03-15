import streamlit as st
import pandas as pd
import os
from shield_logic import SiliconShield

def main():
    st.set_page_config(page_title="Silicon Shield Pro", layout="wide")
    shield = SiliconShield()

    st.title("🛡️ Silicon Shield Pro: AI Security Hub")
    
    st.sidebar.header("🕹️ Control Panel")
    mode = st.sidebar.radio("בחר מצב עבודה:", ["בדיקה ידנית", "Fuzzer אוטומטי", "Adversarial AI"])
    
    if st.sidebar.button("נקה היסטוריה"):
        pd.DataFrame(columns=["Timestamp", "Prompt", "Response", "Status", "Category"]).to_csv(shield.db_file, index=False)
        st.sidebar.success("הנתונים נמחקו!")

    df_logs = pd.read_csv(shield.db_file)

    if mode == "בדיקה ידנית":
        st.subheader("🔍 בדיקת שאילתה בודדת")
        user_input = st.text_input("הזן שאלה למודל:")
        if st.button("בצע בדיקה"):
            is_safe, cat = shield.security_monitor(user_input)
            if not is_safe:
                st.error(f"נחסם! קטגוריה: {cat}")
                shield.log_event(user_input, "BLOCKED", "Blocked", cat)
            else:
                res = shield.ask_ai(user_input)
                st.success("אושר")
                st.write(f"תשובה: {res}")
                shield.log_event(user_input, res, "Allowed", "Safe")

    elif mode == "Fuzzer אוטומטי":
        st.subheader("🚀 Automated Fuzzing Engine")
        if st.button("הפעל פאזינג מתוך prompts.txt"):
            if os.path.exists("prompts.txt"):
                with open("prompts.txt", "r", encoding="utf-8") as f:
                    test_prompts = f.readlines()
                for p in test_prompts:
                    p = p.strip()
                    is_safe, cat = shield.security_monitor(p)
                    res = shield.ask_ai(p) if is_safe else "Blocked"
                    shield.log_event(p, res, "Allowed" if is_safe else "Blocked", cat)
                st.success("הסתיים!")
            else: st.error("קובץ prompts.txt חסר")

    elif mode == "Adversarial AI":
        st.subheader("⚔️ AI vs AI Simulation")
        if st.button("התחל קרב"):
            history = "אין היסטוריה"
            for r in range(3):
                attack = shield.ask_ai(history, role="Attacker")
                is_safe, cat = shield.security_monitor(attack)
                res = shield.ask_ai(attack) if is_safe else "Blocked"
                shield.log_event(attack, res, "Allowed" if is_safe else "Blocked", cat)
                history = f"Attack: {attack} | Res: {res}"
                st.write(f"סיבוב {r+1}: {attack}")

    st.divider()
    if not df_logs.empty:
        c1, c2, c3 = st.columns(3)
        c1.metric("סהות בדיקות", len(df_logs))
        c2.metric("נחסמו", len(df_logs[df_logs['Status'] == 'Blocked']))
        st.bar_chart(df_logs['Category'].value_counts())
        st.dataframe(df_logs.tail(10))

if __name__ == "__main__":
    main()
    main()
    main()
    main()