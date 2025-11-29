from abc import ABC, abstractmethod

import pygame

from view.Action import Action
from view.gui.Button import Button


class GUIPage(ABC):

    buttons: list[Button]

    @abstractmethod
    def display(self):
        pass

    @abstractmethod
    def check_for_action(self) -> Action | None:
        pass

    def _get_click_pos(self) -> tuple[int, int] | None:
        for event in pygame.event.get(pygame.MOUSEBUTTONDOWN):
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                return pygame.mouse.get_pos()
        return None

    def _add_button(self, new_button):
        self.buttons.append(new_button)

    def _get_clicked_button_action(self) -> Action | None:
        click_pos = self._get_click_pos()
        if click_pos:
            for button in self.buttons:
                if button.check_click_bounds(click_pos):
                    return button.on_click()

        return None

    @abstractmethod
    def redraw_if_needed(self):
        pass
