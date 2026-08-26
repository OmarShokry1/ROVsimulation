from abc import ABC, abstractmethod


class IDepth(ABC):

    @abstractmethod
    def get_depth(self):
        pass