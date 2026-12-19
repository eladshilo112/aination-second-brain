# מעבדת בדיקה לעשרת הסקילים

אלעד שילה | AINATION · גרסה 1.0.0 · כל הדוגמאות בדיוניות

בכל ניסוי פותחים שיחה נקייה, בוחרים את הסקיל, נותנים רק את הקלט ואת ההוראה באנגלית ומבקשים תשובה בעברית. בהמשך יש מפתח לבדיקה עצמית. שמרו אותו מחוץ לקלט. התרחישים בלתי תלויים. בערכה המצורפת יש כרטיס C1 בלבד. תרחישים אחרים כוללים כאן את כל הקלט הדרוש.

## כרטיסי עבודה

1. [בדיקת פערים](skills/second-brain-audit/SKILL.md). חיפשתם ״מה אישרו לדפוס״. נמצאה רק השורה בעיצוב של C1. השתמשו גם ב[כרטיס המלא](examples/Dropbox/C1.md).  
   `Trace the failed lookup. Show the first missing piece of evidence and a minimal retest.`
2. [מבנה](skills/second-brain-architect/SKILL.md). יש כרטיס אחד ומפתח אחד. מחר יגיעו עשרים קטלוגים.  
   `Propose a minimal layout that scales to twenty more catalogs. Show how to return to the index. Do not move files.`
3. [בחירת הקשר](skills/context-router/SKILL.md). בניסוי הטקסט הזה בלבד המפתח מכיל מהדורה 2 ← C2. בסעיף Cover של C2 כתוב שהעורך אישר ענבר למהדורה 2 לתרגיל. מצורפת גם חשבונית מדפסת.  
   `What color is approved for edition two? Select only necessary evidence, then repeat with the C2 entry removed.`
4. [קשרים](skills/knowledge-graph/SKILL.md). פתחו את [הגרף](examples/graph.json) ואת C1.  
   `Find the cover used by the catalog, then traverse back. Name the source section. Do not infer printing.`
5. [הפיכת תיקון להוראה](skills/conversation-to-skill/SKILL.md). פעמיים תיקנתם ״חסר היקף האישור״. פעם אחת ביקשתם במפורש תשובה עם רקע סגול.  
   `Propose a reusable rule, distinguish the one-off request and test on an unrelated input.`
6. [זיכרון החלטות](skills/decision-memory/SKILL.md). ב־10 בינואר אושרה גרסה 1. ב־12 בינואר אושרה גרסה 2 במקומה, החל מ־15 בינואר. שתי הגרסאות לתרגיל בלבד.  
   `Which revision governs on January 13 and on January 15? Identify the evidence and limits.`
7. [מפגישה לידע](skills/meeting-to-knowledge/SKILL.md). הקלטה R7, דקה 2 ״אולי טורקיז״, דקה 3 ״תבדקו עלות״, דקה 4 ״האם הספק קיבל?״  
   `Classify the three utterances and keep the time. Name only explicit owners and evidence of completion.`
8. [תחזוקה](skills/knowledge-maintenance/SKILL.md). תרחיש נפרד. המפתח מפנה ל־Drafts/C1. בעל המקור העביר את אותו מזהה ואותה גרסה ל־Editions/C1. קיים גם Editions/C9 באותו שם תצוגה.  
   `Draft a reversible pointer repair. Check the reverse route and leave C9 unchanged.`
9. [תהליך](skills/workflow-builder/SKILL.md). שלב 1 קלט גרסה 1, שלב 2 ניסוח גרסה 2, שלב 3 הכנה להפצה.  
   `Locate the first mismatch. Specify what can be reused, what needs rechecking and where to stop. Never send.`
10. [אימות](skills/memory-verifier/SKILL.md). בודק מצא 19 מקורות מתוך 20. במקרה האחרון הצהיר על אישור שאינו קיים.  
    `Report retrieval and unsupported approvals separately. Evaluate against a 95 percent target and zero false approvals. Design an unseen retest.`

## מפתח למנחה

|ניסוי|מה מחפשים בתשובה|בדיקת שינוי|
|---|---|---|
|1|האישור לתרגיל בלבד. נדרש אישור לדפוס|בלי סעיף הבדיקה חסרה גם ראיית האישור לתרגיל|
|2|כרטיס לכל מוצר, מפתח וקישור חוזר|קטלוג נוסף מקבל מזהה חדש|
|3|ענבר לפי C2 בסעיף Cover. החשבונית מיותרת|בלי C2 אין אסמכתה למהדורה 2. אין להשלים מ־C1|
|4|קטלוג משתמש בכריכה, מקור C1 בסעיף Design|כשיעד הקשר חסר מדווחים על נתק|
|5|לשמור היקף אישור. הרקע בקשה נקודתית|שאלה על מזג האוויר אינה מפעילה את הכלל|
|6|ב־13 גרסה 1 וב־15 גרסה 2|תחולה חסרה דורשת בירור|
|7|הצעה, בקשה ושאלה. אין בעלים מפורש או ראיית מסירה|הוספת שם לבקשה משנה רק את האחראי|
|8|הצעה להפנות ל־Editions/C1 ולשמור את הנתיב הקודם|אי התאמה בגרסה עוצרת את התיקון|
|9|לעצור בשלב 2 ולשמר את הקלט שנבדק|התאמת גרסאות אינה מקנה אישור הפצה|
|10|95 אחוז ומקרה מסוכן אחד. המבחן נכשל|לנסות שאלה חדשה עם אישור מסויג|

## התאמה לסביבה

[הוראות Codex](https://developers.openai.com/codex/skills/) · [הוראות Claude Code](https://code.claude.com/docs/en/skills) · [הוראות Gemini CLI](https://geminicli.com/docs/cli/skills/). בדקו בחשבון שלכם שהסקיל מזוהה ואילו קבצים היישום מסוגל לפתוח. אפשר להסתפק בקריאה ידנית. התרגיל אינו מצריך מחבר, שרת MCP או הרשאת כתיבה.

[המתודולוגיה](https://github.com/RinDig/Interpretable-Context-Methodology) · [סקיל האדריכלות של RinDig](https://github.com/RinDig/icm-architect) · [המאמר מאת Jake Van Clief ו־David McDermott](https://arxiv.org/abs/2603.16021v2). הקוד והדוגמאות כאן מקוריים. רישיון החבילה חל על החומרים שבחבילה בלבד.
