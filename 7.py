'''
7)Implement a real-time event processing system using a Queue data structure. The 
System should support the following features:
• Add an Event: When a new event occurs, it should be added to the event queue.
• Process the Next Event: The system should process and remove the event 
that has been in the queue the longest.
• Display Pending Events: Show all the events currently waiting to be processed.
• Cancel an Event: An event can be canceled if it has not been processed.
'''
from collections import deque

# Queue to hold events
event_queue = deque()

def add_event(event):
    event_queue.append(event)
    print(f"Event '{event}' added to the queue.")

def process_next_event():
    if event_queue:
        event = event_queue.popleft()
        print(f"Processing event: '{event}'")
    else:
        print("No events to process.")

def display_pending_events():
    if event_queue:
        print("Pending Events in Queue:")
        for idx, event in enumerate(event_queue, start=1):
            print(f"{idx}. {event}")
    else:
        print("No pending events.")

def cancel_event(event):
    if event in event_queue:
        event_queue.remove(event)
        print(f"Event '{event}' has been canceled.")
    else:
        print(f"Event '{event}' not found or already processed.")

# Main loop for user interaction
while True:
    print("\n1. Add Event\n2. Process Next Event\n3. Display Pending Events\n4. Cancel Event\n5. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        event_name = input("Enter event name: ")
        add_event(event_name)
    elif choice == '2':
        process_next_event()
    elif choice == '3':
        display_pending_events()
    elif choice == '4':
        event_name = input("Enter event name to cancel: ")
        cancel_event(event_name)
    elif choice == '5':
        print("Exiting the system...")
        break
    else:
        print("Invalid choice. Try again.")

