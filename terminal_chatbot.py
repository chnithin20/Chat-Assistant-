 # terminal_chatbot.py
import json
import os
import time
import datetime
import random
import readline   # nicer input experience
import re

MEM_FILE = "memory.json"

# Personality responses
GREETINGS = [
    "Hey! How can I help you today?",
    "Hi there! What's on your mind?",
    "Hello! Ready to chat or tackle some tasks?",
    "Hey! Good to see you. What can I do for you?"
]

ENCOURAGEMENTS = [
    "You've got this! 💪",
    "Keep going — you're doing great!",
    "One step at a time. You're making progress!",
    "Believe in yourself — I do!",
    "Small progress is still progress. Keep it up!"
]

STUDY_TIPS = [
    "Try the Pomodoro technique: 25 min focus, 5 min break.",
    "Study in short bursts — your brain retains more that way.",
    "Teach what you learn to someone (or even to me!) — it solidifies understanding.",
    "Take breaks! Your brain needs rest to consolidate information.",
    "Use active recall: test yourself instead of just re-reading.",
    "Create a distraction-free zone. Put your phone away!",
    "Start with the hardest task when your energy is highest."
]

# --- Utilities ---
def load_memory():
    if os.path.exists(MEM_FILE):
        with open(MEM_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "memories": [],
        "reminders": [],
        "goals": [],
        "habits": {},
        "todos": [],
        "user_name": None
    }

def save_memory(state):
    with open(MEM_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def add_memory(state, key, value):
    state["memories"].append({"key": key, "value": value, "when": datetime.datetime.now().isoformat()})
    save_memory(state)

def find_memories(state, query):
    q = query.lower()
    return [m for m in state["memories"] if q in m["key"].lower() or q in m["value"].lower()]

def add_reminder(state, text, at_iso):
    state["reminders"].append({"text": text, "at": at_iso, "created": datetime.datetime.now().isoformat()})
    save_memory(state)

def list_reminders(state):
    now = datetime.datetime.now()
    out = []
    for r in state["reminders"]:
        at = datetime.datetime.fromisoformat(r["at"])
        status = "due" if at <= now else "upcoming"
        out.append((r["text"], r["at"], status))
    return out

def add_goal(state, goal_text, target_date=None):
    goal = {
        "text": goal_text,
        "created": datetime.datetime.now().isoformat(),
        "target_date": target_date,
        "completed": False
    }
    state["goals"].append(goal)
    save_memory(state)

def complete_goal(state, goal_index):
    if 0 <= goal_index < len(state["goals"]):
        state["goals"][goal_index]["completed"] = True
        state["goals"][goal_index]["completed_at"] = datetime.datetime.now().isoformat()
        save_memory(state)
        return True
    return False

def add_todo(state, task):
    state["todos"].append({"task": task, "created": datetime.datetime.now().isoformat(), "done": False})
    save_memory(state)

def complete_todo(state, index):
    if 0 <= index < len(state["todos"]):
        state["todos"][index]["done"] = True
        save_memory(state)
        return True
    return False

def track_habit(state, habit_name):
    today = datetime.date.today().isoformat()
    if habit_name not in state["habits"]:
        state["habits"][habit_name] = []
    if today not in state["habits"][habit_name]:
        state["habits"][habit_name].append(today)
        save_memory(state)
        return True
    return False

def get_habit_streak(state, habit_name):
    if habit_name not in state["habits"]:
        return 0
    dates = sorted([datetime.date.fromisoformat(d) for d in state["habits"][habit_name]], reverse=True)
    if not dates:
        return 0
    streak = 0
    expected = datetime.date.today()
    for d in dates:
        if d == expected:
            streak += 1
            expected -= datetime.timedelta(days=1)
        else:
            break
    return streak

# --- Conversational AI response generator ---
def handle_input(state, user):
    u = user.strip()
    lower = u.lower()
    
    # Personalization
    name_prefix = f"{state['user_name']}, " if state.get('user_name') else ""

    # Set user name
    if lower.startswith("my name is ") or lower.startswith("call me "):
        name = u.split(" is ")[-1].split(" me ")[-1].strip()
        state["user_name"] = name
        save_memory(state)
        return f"Nice to meet you, {name}! I'll remember that. 😊"
    
    # Commands
    if lower.startswith("remember "):
        # format: remember <key> : <value>  OR remember <value> (key inferred)
        if ":" in u:
            key, val = u[8:].split(":", 1)
            key, val = key.strip(), val.strip()
        else:
            key, val = u[8:].strip(), u[8:].strip()
        add_memory(state, key, val)
        return f"✓ Got it{', ' + state.get('user_name', '') if state.get('user_name') else ''} — I'll remember '{key}': '{val}'."

    if lower.startswith("what do you remember about "):
        topic = u[len("what do you remember about "):].strip()
        hits = find_memories(state, topic)
        if not hits:
            return "I don't have anything saved about that."
        lines = [f"- {h['key']}: {h['value']}" for h in hits]
        return "Here’s what I remember:\n" + "\n".join(lines)

    if lower.startswith("note "):
        text = u[5:].strip()
        add_memory(state, "note", text)
        return "Note saved."

    if lower.startswith("remind me to "):
        # format: remind me to <task> at yyyy-mm-dd HH:MM
        try:
            # try parse " at "
            if " at " in lower:
                parts = u.split(" at ")
                task = parts[0][len("remind me to "):].strip()
                at_str = parts[1].strip()
                # accept YYYY-MM-DD HH:MM or YYYY-MM-DD
                if len(at_str) == 10:
                    at = datetime.datetime.fromisoformat(at_str)
                else:
                    at = datetime.datetime.fromisoformat(at_str)
                add_reminder(state, task, at.isoformat())
                return f"Reminder set for {at.isoformat()} -> {task}"
            else:
                return "Please include a time with 'at' (e.g. remind me to call mom at 2025-11-06 18:30)."
        except Exception as e:
            return f"Couldn't set reminder: {e}"

    if lower.startswith("list reminders") or lower.startswith("show reminders"):
        rems = list_reminders(state)
        if not rems:
            return "No reminders set."
        lines = [f"- {t} at {at} ({status})" for (t, at, status) in rems]
        return "Reminders:\n" + "\n".join(lines)

    # Goals
    if lower.startswith("add goal ") or lower.startswith("set goal "):
        goal_text = u.split(" goal ", 1)[1].strip()
        add_goal(state, goal_text)
        return f"🎯 Goal added: '{goal_text}'. You've got this!"
    
    if lower.startswith("complete goal "):
        try:
            idx = int(u.split(" goal ")[1].strip()) - 1
            if complete_goal(state, idx):
                return f"🎉 Awesome! Goal #{idx+1} completed. Keep crushing it!"
            return "Goal number not found."
        except:
            return "Usage: complete goal <number>"
    
    if lower in ("list goals", "show goals", "my goals"):
        goals = state.get("goals", [])
        if not goals:
            return "No goals set yet. Want to add one?"
        lines = []
        for i, g in enumerate(goals, 1):
            status = "✓" if g["completed"] else "○"
            lines.append(f"{status} {i}. {g['text']}")
        return "Your goals:\n" + "\n".join(lines)
    
    # Todos
    if lower.startswith("todo ") or lower.startswith("add todo "):
        task = u.split("todo ", 1)[1].strip()
        add_todo(state, task)
        return f"✓ Added to your list: '{task}'"
    
    if lower.startswith("done "):
        try:
            idx = int(u.split(" ")[1]) - 1
            if complete_todo(state, idx):
                return f"✓ Nice! Task #{idx+1} marked as done."
            return "Task number not found."
        except:
            return "Usage: done <number>"
    
    if lower in ("list todos", "show todos", "my todos", "todos"):
        todos = [t for t in state.get("todos", []) if not t["done"]]
        if not todos:
            return "Your todo list is clear! 🎉"
        lines = [f"{i}. {t['task']}" for i, t in enumerate(todos, 1)]
        return "Your todos:\n" + "\n".join(lines)
    
    # Habits
    if lower.startswith("track ") or lower.startswith("did "):
        habit = u.split(" ", 1)[1].strip()
        if track_habit(state, habit):
            streak = get_habit_streak(state, habit)
            return f"✓ Tracked '{habit}' for today! 🔥 Streak: {streak} day(s)"
        return f"Already tracked '{habit}' today!"
    
    if lower.startswith("streak "):
        habit = u.split(" ", 1)[1].strip()
        streak = get_habit_streak(state, habit)
        return f"Your '{habit}' streak: {streak} day(s) 🔥"
    
    # Motivation & Tips
    if lower in ("motivate me", "motivation", "encourage me"):
        return random.choice(ENCOURAGEMENTS)
    
    if lower in ("study tip", "study tips", "how to study"):
        return random.choice(STUDY_TIPS)
    
    if lower.startswith("calculate ") or lower.startswith("calc "):
        expr = u.split(" ", 1)[1]
        try:
            # safe eval: allow digits, operators, parentheses, decimal, math functions (optional)
            allowed = "0123456789+-*/(). %"
            if any(c.isalpha() for c in expr):
                return "Only arithmetic allowed in calculate."
            # Preprocess to handle implicit multiplication like 5(120+25)
            expr = re.sub(r'(\d)\(', r'\1*(', expr)
            result = eval(expr, {"__builtins__": {}}, {})
            return f"Result: {result}"
        except Exception as e:
            return f"Error evaluating expression: {e}"

    if lower in ("help", "commands"):
        return ("Commands:\n"
                "\n📝 Memory & Notes:\n"
                "  - my name is <name>\n"
                "  - remember <key>: <value>\n"
                "  - what do you remember about <topic>\n"
                "  - note <text>\n"
                "\n⏰ Reminders:\n"
                "  - remind me to <task> at YYYY-MM-DD HH:MM\n"
                "  - list reminders\n"
                "\n🎯 Goals & Tasks:\n"
                "  - add goal <goal>\n"
                "  - list goals\n"
                "  - complete goal <number>\n"
                "  - todo <task>\n"
                "  - list todos\n"
                "  - done <number>\n"
                "\n🔥 Habits:\n"
                "  - track <habit> or did <habit>\n"
                "  - streak <habit>\n"
                "\n💪 Motivation:\n"
                "  - motivate me\n"
                "  - study tip\n"
                "\n🔢 Utilities:\n"
                "  - calculate <expression>\n"
                "  - exit\n")

    if lower in ("exit", "quit"):
        return "bye"

    # fallback small talk
    if any(word in lower for word in ["hello", "hi", "hey"]):
        return random.choice(GREETINGS)
    
    if "time" in lower or "what time" in lower:
        return "Current time: " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    if "your name" in lower or "who are you" in lower:
        return "I'm your personal AI Chat Companion! I remember things, help with tasks, track goals, and support you daily. 😊"
    
    if any(word in lower for word in ["thanks", "thank you"]):
        return random.choice(["You're welcome!", "Happy to help!", "Anytime! 😊", "My pleasure!"])
    
    if "how are you" in lower:
        return random.choice(["I'm doing great, thanks for asking! How about you?", 
                             "All good here! How can I help you today?",
                             "Feeling helpful! What's up?"])
    
    # default reply (conversational)
    responses = [
        "I'm here to help! Try 'help' to see what I can do.",
        "Not sure what you mean, but I'm here for you! Type 'help' for commands.",
        "I can help with goals, reminders, notes, and more. Type 'help' to explore!"
    ]
    return random.choice(responses)

# --- Main loop ---
def main():
    state = load_memory()
    
    # Welcome message
    print("\n" + "="*60)
    print("  🤖 Personal AI Chat Companion")
    print("="*60)
    if state.get("user_name"):
        print(f"  Welcome back, {state['user_name']}! 😊")
    else:
        print("  Hello! I'm your personal AI companion.")
        print("  Tell me your name with: 'my name is <name>'")
    print("  Type 'help' for commands or just chat naturally!")
    print("="*60 + "\n")
    
    while True:
        try:
            user = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break
        if not user:
            continue
        resp = handle_input(state, user)
        if resp == "bye":
            print("Assistant: Bye — see you later!")
            break
        print("Assistant:", resp)
        # simple reminder checker (non-blocking)
        now = datetime.datetime.now()
        new_list = []
        for r in state["reminders"]:
            at = datetime.datetime.fromisoformat(r["at"])
            if at <= now:
                print(f"\n[REMINDER] {r['text']} (was set for {r['at']})\n")
                # do not re-add (one-off reminders). If you want repeat, extend.
            else:
                new_list.append(r)
        if len(new_list) != len(state["reminders"]):
            state["reminders"] = new_list
            save_memory(state)

if __name__ == "__main__":
    main()
