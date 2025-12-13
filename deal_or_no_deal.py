import random


class Box:
    """
    Represents one box in the Deal or No Deal game.
    Each box has a number, a money value, and an opened status.
    """

    def __init__(self, number, value):
        self.number = number
        self.value = value
        self.opened = False

    def open_box(self):
        self.opened = True
        return self.value


class Banker:
    """
    Responsible for calculating the banker offer.
    """

    def make_offer(self, remaining_values):
        return sum(remaining_values) / len(remaining_values)


class DealOrNoDealGame:
    """
    Controls the overall game logic and flow.
    """

    def __init__(self):
        # 26 money values (must match number of boxes)
        self.money_values = [
            1, 5, 10, 25, 50, 75, 100, 200, 300, 400, 500,
            750, 1000, 5000, 10000, 25000, 50000, 75000,
            100000, 200000, 300000, 400000, 500000,
            750000, 1000000, 0
        ]

        random.shuffle(self.money_values)

        # Create 26 boxes
        self.boxes = []
        for i in range(26):
            self.boxes.append(Box(i + 1, self.money_values[i]))

        self.banker = Banker()
        self.player_box = None

        # Number of boxes opened per round
        self.rounds = [6, 5, 4, 3, 2] + [1] * 9

    def display_available_boxes(self):
        print("\nAvailable boxes:")
        for box in self.boxes:
            if not box.opened and box != self.player_box:
                print(box.number, end=" ")
        print()

    def get_remaining_values(self):
        return [box.value for box in self.boxes if not box.opened]

    def choose_player_box(self):
        while True:
            try:
                choice = int(input("Choose a box to keep (1-26): "))
                if 1 <= choice <= 26:
                    self.player_box = self.boxes[choice - 1]
                    print(f"You chose box {choice} to keep.")
                    break
            except ValueError:
                pass
            print("Invalid choice. Please try again.")

    def open_boxes(self, count):
        for _ in range(count):
            self.display_available_boxes()
            while True:
                try:
                    choice = int(input("Choose a box to open: "))
                    box = self.boxes[choice - 1]

                    if not box.opened and box != self.player_box:
                        value = box.open_box()
                        print(f"Box {choice} contained ${value:,}")
                        break
                except (ValueError, IndexError):
                    pass

                print("Invalid box. Please try again.")

    def reveal_remaining_boxes(self):
        print("\nRemaining boxes:")
        for box in self.boxes:
            if not box.opened:
                print(f"Box {box.number}: ${box.value:,}")

    def play(self):
        print("Welcome to Deal or No Deal!")
        self.choose_player_box()

        for round_number, boxes_to_open in enumerate(self.rounds, start=1):
            print(f"\n--- Round {round_number} ---")
            self.open_boxes(boxes_to_open)

            remaining_values = self.get_remaining_values()
            offer = self.banker.make_offer(remaining_values)

            print(f"\nThe banker offers you: ${offer:,.2f}")
            decision = input("Deal or No Deal? (deal/no): ").lower()

            if decision == "deal":
                print(f"\nYou accepted the deal and won ${offer:,.2f}")
                self.reveal_remaining_boxes()
                return

        # If player never takes a deal
        final_value = self.player_box.open_box()
        print(f"\nYour box contained ${final_value:,}")
        print("Thanks for playing!")


def main():
    game = DealOrNoDealGame()
    game.play()


if __name__ == "__main__":
    main()
