from __future__ import annotations

import copy
from datetime import datetime
import streamlit as st


NAV_ITEMS: list[tuple[str, str]] = [
    ("Home", ":material/home:"),
    ("AI Chat", ":material/chat_bubble_outline:"),
    ("My Documents", ":material/description:"),
    ("Smart Notes", ":material/edit_note:"),
    ("Quiz Generator", ":material/quiz:"),
    ("Flashcards", ":material/style:"),
    ("PDF Tools", ":material/picture_as_pdf:"),
    ("Document Comparison", ":material/compare_arrows:"),
]


SAMPLE_DOCUMENTS: list[dict] = [
    {
        "id": "doc_1",
        "name": "Operating_Systems_Lecture_04.pdf",
        "size": "2.4 MB",
        "upload_date": "Nov 26, 2026",
        "status": "Ready (Demo)",
        "pages": 34,
        "subject": "Computer Science",
        "excerpt": (
            "Chapter 4 covers CPU scheduling algorithms (FCFS, SJF, Round Robin, "
            "Multilevel Feedback Queue), context-switch overhead, and Starvation mitigation via aging."
        ),
    },
    {
        "id": "doc_2",
        "name": "Organic_Chemistry_Reaction_Mechanisms.pdf",
        "size": "3.8 MB",
        "upload_date": "Nov 25, 2026",
        "status": "Ready (Demo)",
        "pages": 48,
        "subject": "Chemistry",
        "excerpt": (
            "Detailed comparison of SN1 and SN2 nucleophilic substitution pathways, "
            "carbocation stability, solvent polarity effects, and stereochemical inversion."
        ),
    },
    {
        "id": "doc_3",
        "name": "Macroeconomics_Monetary_Policy_Notes.pdf",
        "size": "1.6 MB",
        "upload_date": "Nov 24, 2026",
        "status": "Ready (Demo)",
        "pages": 22,
        "subject": "Economics",
        "excerpt": (
            "Examines central bank open market operations, interest rate transmission, "
            "the IS-LM framework, and inflation targeting under supply shocks."
        ),
    },
]


SAMPLE_CHATS: dict[str, dict] = {
    "chat_1": {
        "id": "chat_1",
        "title": "CPU Scheduling Summary",
        "doc_name": "Operating_Systems_Lecture_04.pdf",
        "updated": "10:42 AM",
        "messages": [
            {
                "role": "user",
                "content": "Summarize the key CPU scheduling algorithms from Operating_Systems_Lecture_04.pdf.",
                "timestamp": "10:41 AM",
            },
            {
                "role": "assistant",
                "content": (
                    "**Sample Frontend Demo Summary — Operating_Systems_Lecture_04.pdf**\n\n"
                    "Here is a structured overview of the scheduling algorithms covered in your study file:\n\n"
                    "1. **First-Come, First-Served (FCFS):** Non-preemptive queue based on arrival order. Simple to implement, but prone to the *convoy effect* when a long CPU burst blocks shorter jobs.\n"
                    "2. **Shortest Job Next / First (SJF):** Optimal average waiting time for a known burst set, but requires estimating future CPU burst lengths.\n"
                    "3. **Round Robin (RR):** Preemptive time-sliced scheduling using a fixed quantum `q`. Balances responsiveness and fairness; smaller `q` lowers response latency but raises context-switch overhead.\n"
                    "4. **Multilevel Feedback Queue (MLFQ):** Dynamically promotes or demotes processes across priority queues based on CPU behavior, preventing starvation through periodic aging.\n\n"
                    "*Note: This is a static frontend preview response for UI demonstration.*"
                ),
                "timestamp": "10:42 AM",
            },
        ],
    },
    "chat_2": {
        "id": "chat_2",
        "title": "SN1 vs SN2 Mechanisms",
        "doc_name": "Organic_Chemistry_Reaction_Mechanisms.pdf",
        "updated": "Yesterday",
        "messages": [
            {
                "role": "user",
                "content": "Explain the difference between SN1 and SN2 in simple language.",
                "timestamp": "4:15 PM",
            },
            {
                "role": "assistant",
                "content": (
                    "**Sample Frontend Demo Explanation — Organic_Chemistry_Reaction_Mechanisms.pdf**\n\n"
                    "Think of **SN2** as a single coordinated swap: the incoming nucleophile pushes the leaving group out from the opposite side in **one step** (bimolecular, backside attack, inversion of stereochemistry).\n\n"
                    "Think of **SN1** as a two-step handover: the leaving group departs *first* to form a flat carbocation intermediate, and the nucleophile attacks afterward from either face (unimolecular, leads to racemization).\n\n"
                    "- **Best substrate for SN2:** Methyl & primary halides (less steric hindrance).\n"
                    "- **Best substrate for SN1:** Tertiary halides (stable carbocation).\n\n"
                    "*Note: This is a static frontend preview response for UI demonstration.*"
                ),
                "timestamp": "4:16 PM",
            },
        ],
    },
    "chat_3": {
        "id": "chat_3",
        "title": "IS-LM Exam Prep Questions",
        "doc_name": "Macroeconomics_Monetary_Policy_Notes.pdf",
        "updated": "Nov 24",
        "messages": [
            {
                "role": "user",
                "content": "Give me 3 likely exam questions on monetary policy transmission.",
                "timestamp": "2:08 PM",
            },
            {
                "role": "assistant",
                "content": (
                    "**Sample Frontend Demo Questions — Macroeconomics_Monetary_Policy_Notes.pdf**\n\n"
                    "1. *Short Essay:* Trace how an expansionary open market purchase shifts the LM curve and affects equilibrium output and interest rates.\n"
                    "2. *Analysis:* Under what conditions does the liquidity trap limit the effectiveness of conventional monetary policy?\n"
                    "3. *Comparison:* Contrast interest-rate targeting with monetary-aggregate targeting during an unexpected velocity shock.\n\n"
                    "*Note: This is a static frontend preview response for UI demonstration.*"
                ),
                "timestamp": "2:09 PM",
            },
        ],
    },
}


SAMPLE_NOTES: list[dict] = [
    {
        "id": "note_1",
        "title": "CPU Scheduling & Starvation Mitigation",
        "subject": "Computer Science",
        "last_edited": "Nov 26, 2026",
        "content": (
            "## Key Takeaways\n"
            "- **Turnaround Time** = Completion Time - Arrival Time\n"
            "- **Waiting Time** = Turnaround Time - Burst Time\n"
            "- **Aging** gradually increases the priority of waiting processes so low-priority tasks do not starve.\n\n"
            "## Exam Tip\n"
            "Always draw a Gantt chart before computing average waiting time in Round Robin problems."
        ),
    },
    {
        "id": "note_2",
        "title": "Nucleophilic Substitution Quick Sheet",
        "subject": "Chemistry",
        "last_edited": "Nov 25, 2026",
        "content": (
            "## SN1 vs SN2 Comparison\n"
            "- **SN1:** Rate = k[R-X], polar protic solvents favored, carbocation rearrangements possible.\n"
            "- **SN2:** Rate = k[R-X][Nu], polar aprotic solvents favored (DMSO, acetone), Walden inversion.\n\n"
            "## Leaving Group Trend\n"
            "I- > Br- > Cl- >> F- (weak bases make the best leaving groups)."
        ),
    },
    {
        "id": "note_3",
        "title": "Monetary Policy & IS-LM Shifts",
        "subject": "Economics",
        "last_edited": "Nov 24, 2026",
        "content": (
            "## Core Relationships\n"
            "- **IS Curve:** Goods market equilibrium (Investment = Saving); downward sloping.\n"
            "- **LM Curve:** Money market equilibrium (Money Demand = Money Supply); upward sloping.\n\n"
            "## Policy Mix\n"
            "Expansionary fiscal policy shifts IS right (higher r and Y); accommodating monetary policy shifts LM right to prevent crowding out."
        ),
    },
    {
        "id": "note_4",
        "title": "Eigenvalues & Diagonalization Summary",
        "subject": "Mathematics",
        "last_edited": "Nov 22, 2026",
        "content": (
            "## Definition\n"
            "For a square matrix A, a non-zero vector v is an eigenvector if Av = lambda * v.\n\n"
            "## Finding Eigenvalues\n"
            "Solve the characteristic equation det(A - lambda*I) = 0, then find the null space of (A - lambda*I) for each eigenvalue."
        ),
    },
]


SAMPLE_FLASHCARD_DECKS: dict[str, dict] = {
    "Operating Systems Essentials": {
        "subject": "Computer Science",
        "cards": [
            {
                "front": "What is the Convoy Effect in CPU scheduling?",
                "back": "A slowdown in FCFS scheduling where multiple short CPU-bound or I/O-bound processes wait behind one long CPU-intensive process, lowering overall utilization.",
            },
            {
                "front": "How does Aging prevent starvation?",
                "back": "Aging progressively increases the priority of processes that wait in the ready queue for a long duration, guaranteeing eventual CPU execution.",
            },
            {
                "front": "What happens if the Round Robin time quantum is too small?",
                "back": "Interactive responsiveness improves, but frequent context switches add substantial CPU overhead and reduce effective throughput.",
            },
            {
                "front": "Define Turnaround Time.",
                "back": "The total interval from the time a process is submitted (arrival) to the time it completes execution (Completion Time - Arrival Time).",
            },
            {
                "front": "Why is true Shortest Job First (SJF) hard to implement directly?",
                "back": "The OS cannot know the exact length of a process's next CPU burst in advance and must estimate it using exponential averaging.",
            },
        ],
    },
    "Organic Chemistry Mechanisms": {
        "subject": "Chemistry",
        "cards": [
            {
                "front": "What is the rate law for an SN2 reaction?",
                "back": "Second-order overall: Rate = k[Substrate][Nucleophile], because both species participate in the single concerted transition state.",
            },
            {
                "front": "Which solvent class accelerates SN2 reactions and why?",
                "back": "Polar aprotic solvents (e.g., DMSO, DMF, acetone), because they solvate cations without hydrogen-bonding to and cage-trapping the nucleophile.",
            },
            {
                "front": "What stereochemical outcome characterizes SN1 reactions?",
                "back": "Racemization (typically slight excess of inversion) due to attack on both faces of a planar sp2 carbocation intermediate.",
            },
            {
                "front": "Order alkyl halides by reactivity toward SN1.",
                "back": "Tertiary > Secondary >> Primary > Methyl, mirroring carbocation stability from hyperconjugation and inductive effects.",
            },
        ],
    },
    "Macroeconomics Core Terms": {
        "subject": "Economics",
        "cards": [
            {
                "front": "What does the IS curve represent?",
                "back": "Combinations of real interest rates and output where planned investment equals saving (goods market equilibrium).",
            },
            {
                "front": "What is the Crowding Out effect?",
                "back": "When expansionary fiscal policy raises interest rates, reducing private-sector investment spending and partially offsetting the fiscal stimulus.",
            },
            {
                "front": "What characterizes a Liquidity Trap?",
                "back": "Near-zero nominal interest rates where money and short-term bonds become near-perfect substitutes, making conventional money expansion ineffective.",
            },
        ],
    },
}


SAMPLE_QUIZ_BANK: dict[str, list[dict]] = {
    "Computer Science": [
        {
            "type": "MCQ",
            "question": "Which scheduling algorithm suffers most directly from the convoy effect?",
            "options": [
                "First-Come, First-Served (FCFS)",
                "Shortest Remaining Time First (SRTF)",
                "Round Robin (RR)",
                "Multilevel Feedback Queue (MLFQ)",
            ],
            "answer": "First-Come, First-Served (FCFS)",
            "explanation": "In non-preemptive FCFS, shorter jobs queued behind a long CPU-burst process must wait until it finishes.",
        },
        {
            "type": "MCQ",
            "question": "Which technique prevents indefinite blocking (starvation) in priority scheduling?",
            "options": [
                "Swapping",
                "Aging",
                "Paging",
                "Spooling",
            ],
            "answer": "Aging",
            "explanation": "Aging gradually boosts the priority of processes waiting in the ready queue over time.",
        },
        {
            "type": "Short Answer",
            "question": "Briefly explain the trade-off when choosing the time quantum q in Round Robin scheduling.",
            "sample_answer": "A very small quantum reduces response time but increases context-switch overhead; a very large quantum reduces overhead but makes Round Robin behave like FCFS.",
            "explanation": "Ideal time quanta are typically set so ~80% of CPU bursts finish within a single quantum.",
        },
        {
            "type": "MCQ",
            "question": "Which metric measures the interval from process submission to process completion?",
            "options": [
                "Response Time",
                "Throughput",
                "Turnaround Time",
                "Dispatch Latency",
            ],
            "answer": "Turnaround Time",
            "explanation": "Turnaround Time = Completion Time minus Arrival Time (includes waiting + execution).",
        },
        {
            "type": "MCQ",
            "question": "What happens in Round Robin as the time quantum approaches infinity?",
            "options": [
                "It approximates Shortest Job First",
                "It degrades into First-Come, First-Served",
                "Context switches become continuous",
                "Starvation becomes guaranteed",
            ],
            "answer": "It degrades into First-Come, First-Served",
            "explanation": "Every process finishes its CPU burst before its time slice expires, matching non-preemptive FCFS.",
        },
    ],
    "Chemistry": [
        {
            "type": "MCQ",
            "question": "Which substrate reacts fastest in an SN2 reaction?",
            "options": [
                "CH3Br (Methyl bromide)",
                "(CH3)2CHBr (Isopropyl bromide)",
                "(CH3)3CBr (tert-Butyl bromide)",
                "Neopentyl bromide",
            ],
            "answer": "CH3Br (Methyl bromide)",
            "explanation": "SN2 requires backside attack, so minimal steric hindrance gives the fastest reaction rate.",
        },
        {
            "type": "MCQ",
            "question": "What intermediate is formed during the rate-determining step of an SN1 reaction?",
            "options": [
                "Carbanion",
                "Free radical",
                "Carbocation",
                "Pentacoordinate transition state only",
            ],
            "answer": "Carbocation",
            "explanation": "SN1 proceeds via unimolecular departure of the leaving group to generate a planar carbocation.",
        },
        {
            "type": "Short Answer",
            "question": "Why are polar aprotic solvents preferred over polar protic solvents for SN2 reactions?",
            "sample_answer": "Polar aprotic solvents stabilize cations without hydrogen-bonding to the nucleophile, keeping the nucleophile unencumbered and reactive.",
            "explanation": "Protic solvents form a tight solvation shell around anionic nucleophiles, raising the activation barrier.",
        },
        {
            "type": "MCQ",
            "question": "Which stereochemical outcome occurs at a chiral carbon undergoing SN2?",
            "options": [
                "Complete retention of configuration",
                "100% inversion of configuration",
                "Complete racemization",
                "No stereochemical change",
            ],
            "answer": "100% inversion of configuration",
            "explanation": "Concerted backside nucleophilic attack produces Walden inversion.",
        },
        {
            "type": "MCQ",
            "question": "Which halide is generally the best leaving group in aqueous/protic media?",
            "options": [
                "F-",
                "Cl-",
                "Br-",
                "I-",
            ],
            "answer": "I-",
            "explanation": "Iodide is the weakest base among the halides and is highly polarizable, making it the best leaving group.",
        },
    ],
    "Economics": [
        {
            "type": "MCQ",
            "question": "In the IS-LM model, an expansionary monetary policy shifts which curve?",
            "options": [
                "IS curve to the right",
                "IS curve to the left",
                "LM curve to the right",
                "LM curve to the left",
            ],
            "answer": "LM curve to the right",
            "explanation": "Increasing the real money supply lowers equilibrium interest rates for any level of output, shifting LM rightward.",
        },
        {
            "type": "MCQ",
            "question": "What does 'crowding out' refer to after an increase in government spending?",
            "options": [
                "Higher interest rates reducing private investment",
                "Lower inflation reducing consumer savings",
                "Central banks lowering reserve requirements",
                "Increased exports lowering domestic demand",
            ],
            "answer": "Higher interest rates reducing private investment",
            "explanation": "Higher output raises money demand and interest rates, dampening interest-sensitive private investment.",
        },
        {
            "type": "Short Answer",
            "question": "State one reason why central banks use an inflation target instead of pure money-supply growth rules.",
            "sample_answer": "Money demand velocity can be unstable due to financial innovation, making rigid money-supply rules unreliable predictors of inflation.",
            "explanation": "Modern central banks mostly use short-term policy interest rates anchored to inflation expectations.",
        },
        {
            "type": "MCQ",
            "question": "Which tool is most commonly used day-to-day by central banks to adjust liquidity?",
            "options": [
                "Corporate tax changes",
                "Open market operations",
                "Minimum wage legislation",
                "Tariff adjustments",
            ],
            "answer": "Open market operations",
            "explanation": "Buying and selling government securities directly adjusts bank reserves and short-term policy rates.",
        },
        {
            "type": "MCQ",
            "question": "Along the IS curve, higher real interest rates are associated with:",
            "options": [
                "Higher planned investment and higher output",
                "Lower planned investment and lower output",
                "Unchanged output",
                "Higher money supply",
            ],
            "answer": "Lower planned investment and lower output",
            "explanation": "Higher borrowing costs reduce investment demand, lowering equilibrium GDP in the goods market.",
        },
    ],
}


def format_file_size(num_bytes: int) -> str:
    """Format byte count into a clean human-readable string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def init_session_state() -> None:
    """Initialize all demo frontend session state keys once per session."""
    if "initialized" in st.session_state:
        return

    st.session_state.initialized = True
    st.session_state.current_page = "Home"
    st.session_state.documents = copy.deepcopy(SAMPLE_DOCUMENTS)
    st.session_state.preview_doc_id = None

    st.session_state.chats = copy.deepcopy(SAMPLE_CHATS)
    st.session_state.active_chat_id = "chat_1"
    st.session_state.chat_counter = 4
    st.session_state.copied_msg_key = None

    st.session_state.notes = copy.deepcopy(SAMPLE_NOTES)
    st.session_state.selected_note_id = "note_1"
    st.session_state.creating_note = False

    st.session_state.quiz_questions = copy.deepcopy(SAMPLE_QUIZ_BANK["Computer Science"])
    st.session_state.quiz_subject = "Computer Science"
    st.session_state.quiz_doc = SAMPLE_DOCUMENTS[0]["name"]
    st.session_state.quiz_difficulty = "Medium"
    st.session_state.quiz_type = "Mixed"
    st.session_state.quiz_index = 0
    st.session_state.quiz_answers = {}
    st.session_state.quiz_submitted = {}
    st.session_state.quiz_generated = True

    first_deck = next(iter(SAMPLE_FLASHCARD_DECKS.keys()))
    st.session_state.fc_deck = first_deck
    st.session_state.fc_index = 0
    st.session_state.fc_flipped = False
    st.session_state.fc_order = list(range(len(SAMPLE_FLASHCARD_DECKS[first_deck]["cards"])))
    st.session_state.fc_reviewed = set()

    st.session_state.pdf_tool_active = "Merge PDF"
    st.session_state.pdf_tool_result = None

    st.session_state.compare_done = True
    st.session_state.compare_doc_a = SAMPLE_DOCUMENTS[0]["name"]
    st.session_state.compare_doc_b = SAMPLE_DOCUMENTS[2]["name"]


def create_new_chat(doc_name: str | None = None, initial_prompt: str | None = None) -> str:
    """Create a new demo conversation in session state and set it active."""
    idx = st.session_state.chat_counter
    st.session_state.chat_counter += 1
    chat_id = f"chat_{idx}"

    default_doc = (
        doc_name
        or (st.session_state.documents[0]["name"] if st.session_state.documents else "No PDF selected")
    )
    now_str = datetime.now().strftime("%I:%M %p").lstrip("0")

    messages: list[dict] = []
    title = f"New Study Session {idx}"
    if initial_prompt:
        from components.chat_ui import get_demo_response

        title = initial_prompt[:28] + ("..." if len(initial_prompt) > 28 else "")
        messages.append({"role": "user", "content": initial_prompt, "timestamp": now_str})
        messages.append(
            {
                "role": "assistant",
                "content": get_demo_response(initial_prompt, default_doc),
                "timestamp": now_str,
            }
        )

    st.session_state.chats[chat_id] = {
        "id": chat_id,
        "title": title,
        "doc_name": default_doc,
        "updated": "Just now",
        "messages": messages,
    }
    st.session_state.active_chat_id = chat_id
    st.session_state.current_page = "AI Chat"
    return chat_id


def navigate_to(page_name: str) -> None:
    """Switch the active workspace view."""
    st.session_state.current_page = page_name
