from abc import ABC, abstractmethod


class StudentBase(ABC):

    @abstractmethod
    def calculate_total(self):
        pass

    @abstractmethod
    def calculate_percentage(self):
        pass

    @abstractmethod
    def calculate_grade(self):
        pass