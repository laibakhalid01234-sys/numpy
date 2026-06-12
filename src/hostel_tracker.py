
import numpy as np
import os 

FILE_NAME = "data/hostel_data.npz"

def occupy_rooms(hostel_grid, expense_ledger):
    choice = input("Do you want to occupy a room? (y/n): ").lower().strip()
    if choice == "y":
        try:
            floor = int(input("Enter the floor number (1 to 5): "))
            room = int(input("Enter the room number (1 to 10): "))
            
            if 1 <= floor <= 5 and 1 <= room <= 10:
                if hostel_grid[floor-1, room-1] == 1:
                    print("This room is already occupied!")
                else:
                    hostel_grid[floor-1, room-1] = 1
                    print(f" Success: Floor {floor}, Room {room} is now occupied.")
                    save_state(hostel_grid, expense_ledger)
            else:
                print(" Invalid floor or room number.")
        except ValueError:
            print("Please enter valid integers.")

def display_empty_rooms(hostel_grid):
    coords = np.argwhere(hostel_grid == 0)
    print("\n Empty Rooms [Floor, Room]:")
    # Adding 1 to adjust 0-indexing to human-readable 1-indexing
    for floor, room in coords:
        print(f"Floor: {floor + 1}, Room: {room + 1}")

def total_bill_per_room(expense_ledger):
    return np.sum(expense_ledger, axis=2)
    
def floor_wise_expense(expense_ledger):
    electricity = expense_ledger[:, :, 1]  
    floor_electric_bill = np.sum(electricity, axis=1)
    
    # Using your cool one-line max + index trick!
    max_bill_idx = np.argmax(floor_electric_bill)
    
    print(f"\n Max Electricity: Floor {max_bill_idx + 1} has the highest bill of Rs. {floor_electric_bill[max_bill_idx]}")
    
def check_bill_limit(expense_ledger):
    total_bill = total_bill_per_room(expense_ledger)
    coords = np.argwhere(total_bill > 10000)
    
    print("\n Budget Alerts (> 10,000):")
    if len(coords) == 0:
        print("All rooms are within the budget limit.")
    for x, y in coords:
        print(f"Floor {x+1}, Room {y+1} has crossed the limit with a bill of Rs. {total_bill[x, y]}")

def save_state(hostel_grid, expense_ledger):
    np.savez(FILE_NAME, hostelGrid=hostel_grid, expenseLedger=expense_ledger)
    print(" Data saved successfully.")

def load_data():
    if os.path.exists(FILE_NAME):
        print(" Loading previous data...")
        data = np.load(FILE_NAME)
        return data["hostelGrid"], data["expenseLedger"]
    else:
        print(" Creating fresh data...")
        hostel_grid = np.zeros((5, 10))
        # 3 expenses: [Food, Electricity, Internet]
        expense_ledger = np.random.randint(500, 5000, size=(5, 10, 3))
        return hostel_grid, expense_ledger

# Main Execution Flow
if __name__ == "__main__":
    hostel_grid, expense_ledger = load_data()
    
    # Run features
    occupy_rooms(hostel_grid, expense_ledger)
    display_empty_rooms(hostel_grid)
    floor_wise_expense(expense_ledger)
    check_bill_limit(expense_ledger)
    
    # Final backup save
    save_state(hostel_grid, expense_ledger)
    



