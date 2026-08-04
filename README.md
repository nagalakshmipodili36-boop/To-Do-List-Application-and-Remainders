# To-Do List & Reminder (Python Tkinter)

A simple **To-Do List and Reminder** desktop application built with **Python** and **Tkinter**. This application helps users manage daily tasks through an easy-to-use graphical interface while storing tasks locally for future use.

## Features

* ➕ Add new tasks
* 🗑️ Delete selected tasks
* 📋 Display all tasks in a list
* 🔔 Set quick reminders for entered tasks
* ❌ Clear all tasks with confirmation
* 💾 Automatically save tasks to a local text file (`tasks.txt`)
* 📂 Automatically load saved tasks when the application starts

## Technologies Used

* Python 3
* Tkinter (GUI)
* OS Module (File Handling)

## How It Works

1. Enter a task in the input field.
2. Click **Add Task** to save it.
3. Select a task and click **Delete Task** to remove it.
4. Click **Reminder** to display a reminder popup for the entered task.
5. Click **Clear All** to remove all tasks after confirmation.
6. All tasks are automatically saved and reloaded the next time the application is opened.

## Project Structure

```
├── main.py
├── tasks.txt   # Created automatically to store tasks
└── README.md
```

## Future Enhancements

* Add task deadlines and due dates
* Notification-based reminders
* Task priority levels
* Mark tasks as completed
* Dark mode support
* Search and filter tasks

## Purpose

This project demonstrates the basics of **Python GUI development**, **event handling**, **file management**, and **Tkinter widgets**. It is suitable for beginners who want to learn how to build simple desktop applications using Python.
