from random import choice, randint

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)
SNAKE_HEAD_COLOR = (255, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


# Тут опишите все классы игры.
class GameObject():
    """Общий класс для всех экземпляров объектов игры"""

    def __init__(
            self,
            body_color=tuple([255, 255, 255]),
            position=tuple([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
    ) -> None:
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Функция отрисовки объекта"""
        """Должна быть переопределена в дочерних классах"""
        pass


class Apple(GameObject):
    """Класс игрового объекта Apple"""

    def __init__(
            self,
            body_color=tuple([255, 255, 255]),
            position=tuple([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
    ) -> None:
        super().__init__(body_color, position)
        self.body_color = APPLE_COLOR

    def randomize_position(self):
        """Расчет случайного положения яблока"""
        pos_x = randint(0, (SCREEN_WIDTH - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
        pox_y = randint(0, (SCREEN_HEIGHT - GRID_SIZE) // GRID_SIZE) * GRID_SIZE
        self.position = tuple([pos_x, pox_y])

    def draw(self):
        """Отрисовка положения яблока"""
        '''
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        # Отрисовка яблока
        pygame.draw.rect(screen, self.body_color, rect)
        # Отрисовка границы
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
        '''
        poly = [(0, 10), (7, 7), (10, 0), (11, 0), (14, 8), (20, 10),
                (20, 11), (14, 15), (11, 20), (10, 20), (7, 15), (0, 11)]
        # Отрисовка яблока
        pygame.draw.polygon(screen, self.body_color, poly)
        # Отрисовка границы
        pygame.draw.polygon(screen, BORDER_COLOR, poly, 1)


class Snake(GameObject):
    """Класс игрового объекта Snake"""

    def __init__(
            self,
            body_color=SNAKE_COLOR,
            head_color=SNAKE_HEAD_COLOR,
            start_position=tuple([SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2])
    ) -> None:
        super().__init__(body_color)
        self.body_color = SNAKE_COLOR
        self.head_color = SNAKE_HEAD_COLOR
        self.length = 1
        self.positions = list(start_position)
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    @property
    def head_position(self):
        """Получение координат головы змейки"""
        return self.positions[0]

    def move(self):
        """Реализация движения змейки"""
        current_x, current_y = self.head_position

        # Расчет нового значения x для головы
        next_x = current_x + self.direction[0] * GRID_SIZE
        # Обработка выхода за границы экрана
        if next_x < 0:
            next_x = SCREEN_WIDTH - GRID_SIZE
        elif next_x >= SCREEN_WIDTH:
            next_x = 0

        # Расчет нового значения y для головы
        next_y = current_y + self.direction[1] * GRID_SIZE
        # Обработка выхода за границы экрана
        if next_y < 0:
            next_y = SCREEN_HEIGHT - GRID_SIZE
        elif next_y >= SCREEN_HEIGHT:
            next_y = 0

        # Заполнение координат новой головы
        next_head = tuple([next_x, next_y])

        # Пересборка змейки
        for cell in range(len(self.positions), 0):
            self.positions[cell] = self.positions[cell - 1]
        self.positions[0] = next_head

        # Проверка длины змейки и корректировка
        if len(self.positions) > self.length:
            self.last = list.pop(self.positions)

    def update_direction(self):
        """Метод обновления направления после нажатия на кнопку"""
        if self.next_direction:
            self.direction = self.next_direction
        self.next_direction = None

    def draw(self):
        """Отрисовка змейки"""
        # Отрисовка тела
        for cell in self.positions[1:]:  # [:-1]
            rect = (pygame.Rect(cell, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        '''
        # Отрисовка головы
        head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, head_rect)
        pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)
        '''
        # Отрисовка головы
        head_poly = [(0, 20), (10, 0), (11, 0), (20, 20), (11, 16), (10, 16)]
        pygame.draw.polygon(screen, self.head_color, head_poly)
        pygame.draw.polygon(screen, BORDER_COLOR, head_poly, 1)

        # Закрашивание последней ячейки
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)


def main():
    """Основная функция программы"""
    # Инициализация PyGame:
    pygame.init()
    # Тут нужно создать экземпляры классов.
    apple = Apple()
    snake = Snake()

    while True:
        clock.tick(SPEED)

        # Тут опишите основную логику игры.
        


if __name__ == '__main__':
    main()


# Метод draw класса Apple
# def draw(self):
#     rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
#     pygame.draw.rect(screen, self.body_color, rect)
#     pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

# # Метод draw класса Snake
# def draw(self):
#     for position in self.positions[:-1]:
#         rect = (pygame.Rect(position, (GRID_SIZE, GRID_SIZE)))
#         pygame.draw.rect(screen, self.body_color, rect)
#         pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

#     # Отрисовка головы змейки
#     head_rect = pygame.Rect(self.positions[0], (GRID_SIZE, GRID_SIZE))
#     pygame.draw.rect(screen, self.body_color, head_rect)
#     pygame.draw.rect(screen, BORDER_COLOR, head_rect, 1)

#     # Затирание последнего сегмента
#     if self.last:
#         last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
#         pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)

# Функция обработки действий пользователя
# def handle_keys(game_object):
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             raise SystemExit
#         elif event.type == pygame.KEYDOWN:
#             if event.key == pygame.K_UP and game_object.direction != DOWN:
#                 game_object.next_direction = UP
#             elif event.key == pygame.K_DOWN and game_object.direction != UP:
#                 game_object.next_direction = DOWN
#             elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
#                 game_object.next_direction = LEFT
#             elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
#                 game_object.next_direction = RIGHT

# Метод обновления направления после нажатия на кнопку
# def update_direction(self):
#     if self.next_direction:
#         self.direction = self.next_direction
#         self.next_direction = None
