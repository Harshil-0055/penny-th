class Piggy:

    def __init__(self, budget):
        self.budget = budget

    # Calculate Piggy's mood
    def get_mood(self, percentage):

        if percentage < 50:
            return "Happy", "Great going!"

        elif percentage < 80:
            return "Okay", "Keep an eye on it."

        elif percentage <= 100:
            return "Worried", "Slow down!"

        else:
            return "Broke", "Piggy is empty!"

    # Calculate earned badges
    def get_badges(self, expense_count, percentage):

        badges = []

        if expense_count >= 1:
            badges.append("First Step")

        if expense_count >= 10:
            badges.append("Record Keeper")

        if expense_count >= 10 and percentage < 80:
            badges.append("Smart Saver")

        return badges