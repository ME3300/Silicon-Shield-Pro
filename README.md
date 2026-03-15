# 🛡️ Silicon Shield Pro

מערכת אבטחה מתקדמת למודלי שפה (LLMs) הכוללת מנגנוני הגנה אקטיביים, בדיקות עומס לוגיות (Fuzzing) וסימולציות תקיפה אוטומטיות (Adversarial AI).

## יכולות המערכת
- **Guardrails:** סינון קלט ופלט בזמן אמת.
- **Automated Fuzzing:** בדיקת אלפי וקטורי תקיפה מקובץ חיצוני.
- **Adversarial Simulation:** מודל AI שתוקף מודל אחר כדי למצוא פרצות.
- **Security Dashboard:** לוח בקרה ויזואלי לניתוח איומים.

## התקנה
1. וודא ש-Ollama מותקן עם מודל Llama3.
2. התקן ספריות: `pip install requests streamlit pandas`
3. הרץ: `streamlit run main_app.py`