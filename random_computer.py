from random import choice


class RandomComputer:
    @staticmethod
    def location_to_move(board):
        """Randomly chooses two locations to place spooky marks"""
        fields_list = board.fields_list()
        if len(fields_list) == 1:
            return fields_list[0], fields_list[0]
        first_choice = choice(fields_list)
        second_choice = first_choice
        while second_choice == first_choice:
            second_choice = choice(fields_list)
        return [first_choice, second_choice]

    @staticmethod
    def choose_collapse(collapsing_fields, collapse_spooky_marks_dict):
        """"Randomly chooses which of the two given spooky marks
            should be collapsed in the given field"""
        list_of_marks = list(collapse_spooky_marks_dict[collapsing_fields[0]])
        return choice(list_of_marks)