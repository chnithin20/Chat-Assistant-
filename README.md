# 🤖 Personal AI Chat Companion

Your friendly, intelligent terminal-based AI assistant that remembers, helps, and supports you daily.

## Features

### 💬 Natural Conversation
- Chat naturally with a supportive, friendly AI
- Get motivational messages and encouragement
- Receive study tips and productivity advice

### 📝 Memory System
- Store personal preferences and important details
- Quick notes for anything you want to remember
- Searchable memory database

### 🎯 Goal Tracking
- Set and track personal goals
- Mark goals as completed
- View all your goals at a glance

### ✅ Todo Management
- Add tasks to your todo list
- Mark tasks as done
- Keep track of pending items

### 🔥 Habit Tracking
- Track daily habits
- View your current streak
- Build consistency over time

### ⏰ Reminders
- Set time-based reminders
- Get notified when reminders are due
- Never forget important tasks

### 🔢 Utilities
- Simple calculator for quick math
- Current time lookup
- And more!

## Installation

1. Make sure you have Python 3.7+ installed
2. No additional dependencies required (uses only standard library)
3. Run the assistant:

```bash
python terminal_chatbot.py
```

## Usage Examples

### Getting Started
```
You: my name is Alex
Assistant: Nice to meet you, Alex! I'll remember that. 😊

You: help
Assistant: [Shows all available commands]
```

### Memory & Notes
```
You: remember favorite color: blue
Assistant: ✓ Got it, Alex — I'll remember 'favorite color': 'blue'.

You: note Meeting with Sarah tomorrow at 3pm
Assistant: Note saved.

You: what do you remember about color
Assistant: Here's what I remember:
- favorite color: blue
```

### Goals & Tasks
```
You: add goal Learn Python
Assistant: 🎯 Goal added: 'Learn Python'. You've got this!

You: todo Buy groceries
Assistant: ✓ Added to your list: 'Buy groceries'

You: list todos
Assistant: Your todos:
1. Buy groceries

You: done 1
Assistant: ✓ Nice! Task #1 marked as done.
```

### Habit Tracking
```
You: track exercise
Assistant: ✓ Tracked 'exercise' for today! 🔥 Streak: 1 day(s)

You: streak exercise
Assistant: Your 'exercise' streak: 5 day(s) 🔥
```

### Reminders
```
You: remind me to call mom at 2025-11-06 18:30
Assistant: Reminder set for 2025-11-06T18:30:00 -> call mom

You: list reminders
Assistant: Reminders:
- call mom at 2025-11-06T18:30:00 (upcoming)
```

### Motivation & Tips
```
You: motivate me
Assistant: You've got this! 💪

You: study tip
Assistant: Try the Pomodoro technique: 25 min focus, 5 min break.
```

### Utilities
```
You: calculate 25 * 4 + 10
Assistant: Result: 110

You: what time
Assistant: Current time: 2025-11-05 21:45:30
```

## Commands Reference

### 📝 Memory & Notes
- `my name is <name>` - Tell the assistant your name
- `remember <key>: <value>` - Store a memory
- `what do you remember about <topic>` - Search memories
- `note <text>` - Quick note

### ⏰ Reminders
- `remind me to <task> at YYYY-MM-DD HH:MM` - Set reminder
- `list reminders` - View all reminders

### 🎯 Goals & Tasks
- `add goal <goal>` - Add a new goal
- `list goals` - View all goals
- `complete goal <number>` - Mark goal as completed
- `todo <task>` - Add a todo item
- `list todos` - View pending todos
- `done <number>` - Mark todo as done

### 🔥 Habits
- `track <habit>` or `did <habit>` - Track habit for today
- `streak <habit>` - View current streak

### 💪 Motivation
- `motivate me` - Get encouragement
- `study tip` - Get a study/productivity tip

### 🔢 Utilities
- `calculate <expression>` - Do math
- `help` - Show all commands
- `exit` - Quit the assistant

## Data Storage

All your data is stored locally in `memory.json` in the same directory. This includes:
- Personal memories and notes
- Goals and todos
- Habit tracking data
- Reminders
- Your name and preferences

## Tips for Best Experience

1. **Be Natural**: You can chat naturally - the assistant understands casual language
2. **Use Your Name**: Tell it your name for a more personalized experience
3. **Track Daily**: Use habit tracking daily to build streaks
4. **Set Reminders**: Use the reminder feature for time-sensitive tasks
5. **Review Goals**: Regularly check your goals to stay motivated

## Personality

Your AI companion is:
- **Supportive** - Always encouraging and positive
- **Intelligent** - Understands context and remembers details
- **Friendly** - Casual but professional tone
- **Proactive** - Will remind you of things you've stored

## Privacy

All data is stored locally on your machine. Nothing is sent to external servers. Your conversations and personal information remain completely private.

## Future Enhancements

Potential features to add:
- Natural language date parsing ("tomorrow", "next week")
- Recurring reminders
- Goal deadlines and progress tracking
- Export/import data
- Statistics and insights
- Integration with calendar apps

---

**Enjoy your personal AI companion! 🚀**
