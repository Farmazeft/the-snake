from random import choice, randint

import pygame

# Константы для размеров поля, сетки, полигонов головы змейки и яблока:
SCREEN_WIDTH, SCREEN_HEIGHT = int(640), int(480)
GRID_SIZE = int(20)
# GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
# GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
CENTER_CELL = (SCREEN_WIDTH // GRID_SIZE // 2 * GRID_SIZE,
               SCREEN_HEIGHT // GRID_SIZE // 2 * GRID_SIZE)
BASE_SNAKE_HEAD_UP = [(0, 20), (10, 0), (11, 0), (20, 20),
                      (19, 20), (11, 16), (10, 16), (1, 20)]
BASE_SNAKE_HEAD_DOWN = [(0, 0), (10, 20), (11, 20), (20, 0),
                        (19, 0), (11, 5), (10, 5), (1, 0)]
BASE_SNAKE_HEAD_LEFT = [(20, 20), (0, 11), (0, 10), (20, 0),
                        (20, 1), (16, 10), (16, 11), (20, 19)]
BASE_SNAKE_HEAD_RIGHT = [(0, 0), (20, 10), (20, 11), (0, 20),
                         (0, 19), (5, 11), (5, 10), (0, 1)]
BASE_APPLE = [(0, 10), (7, 7), (10, 0), (11, 0), (14, 7), (20, 10),
              (20, 11), (14, 14), (11, 20), (10, 20), (7, 14), (0, 11)]

# Направления движения:
UP: tuple[int, int] = (0, -1)
DOWN: tuple[int, int] = (0, 1)
LEFT: tuple[int, int] = (-1, 0)
RIGHT: tuple[int, int] = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR: tuple[int, int, int] = (0, 0, 0)

# Цвет границы ячейки - синий:
BORDER_COLOR: tuple[int, int, int] = (0, 0, 255)

# Цвет яблока - красный:
APPLE_COLOR: tuple[int, int, int] = (255, 0, 0)

# Цвет змейки - зеленый, головы - желтый:
SNAKE_COLOR: tuple[int, int, int] = (0, 255, 0)
SNAKE_HEAD_COLOR: tuple[int, int, int] = (255, 255, 0)

# Скорость движения змейки:
SPEED: int = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


class GameObject():
    """Общий класс для всех объектов игры"""

    def __init__(
            self,
            body_color: tuple[int, int, int],
            position: tuple[int, int]
    ) -> None:
        self.body_color = body_color
        self.position = position

    def draw(self) -> None:
        """Функция отрисовки объекта"""
        """Должна быть переопределена в дочерних классах"""
        pass


class Apple(GameObject):
    """Класс игрового объекта Apple"""

    def __init__(
            self,
            body_color=APPLE_COLOR,
            position=CENTER_CELL
    ) -> None:
        super().__init__(body_color, position)
        self.randomize_position()

    def randomize_position(self) -> None:
        """Расчет случайного положения яблока"""
        random_x = randint(0, (SCREEN_WIDTH - GRID_SIZE) // GRID_SIZE)
        pos_x = random_x * GRID_SIZE

        random_y = randint(0, (SCREEN_HEIGHT - GRID_SIZE) // GRID_SIZE)
        pos_y = random_y * GRID_SIZE

        self.position = (pos_x, pos_y)

    def draw(self) -> None:
        """Отрисовка положения яблока"""
        # Расчет новых координат полигона
        poly = [(self.position[0] + point[0], self.position[1] + point[1])
                for point in BASE_APPLE]
        # Отрисовка яблока
        pygame.draw.polygon(screen, self.body_color, poly)
        # Отрисовка границы
        pygame.draw.polygon(screen, BORDER_COLOR, poly, 1)


class Snake(GameObject):
    """Класс игрового объекта Snake"""

    def __init__(
            self,
            body_color=SNAKE_COLOR,
            position=CENTER_CELL
    ) -> None:
        super().__init__(body_color, position)
        self.head_color = SNAKE_HEAD_COLOR
        self.length: int = int(1)
        self.positions = [CENTER_CELL]
        self.direction = RIGHT
        self.next_direction: tuple[int, int] | None = None
        self.last: tuple[int, int] | None = None

    @property
    def head_position(self):
        """Получение координат головы змейки"""
        return self.positions[0]

    def move(self) -> None:
        """Реализация движения змейки"""
        current_x, current_y = self.head_position

        # Расчет нового x для головы и обработка выхода за границы экрана
        next_x = current_x + self.direction[0] * GRID_SIZE
        if next_x < 0:
            next_x = SCREEN_WIDTH - GRID_SIZE
        elif next_x >= SCREEN_WIDTH:
            next_x = 0

        # Расчет нового y для головы и обработка выхода за границы экрана
        next_y = current_y + self.direction[1] * GRID_SIZE
        if next_y < 0:
            next_y = SCREEN_HEIGHT - GRID_SIZE
        elif next_y >= SCREEN_HEIGHT:
            next_y = 0

        # Добавление новой головы
        self.positions.insert(0, (next_x, next_y))

        # Проверка длины змейки и корректировка
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def update_direction(self) -> None:
        """Метод обновления направления после нажатия на кнопку"""
        if self.next_direction:
            self.direction = self.next_direction
        self.next_direction = None

    def draw(self) -> None:
        """Отрисовка змейки"""
        # Отрисовка тела
        for cell in self.positions[1:]:  # [:-1]
            rect = (pygame.Rect(cell, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        # Отрисовка головы в зависимости от направления движения
        if self.direction == UP:
            base = BASE_SNAKE_HEAD_UP
        elif self.direction == DOWN:
            base = BASE_SNAKE_HEAD_DOWN
        elif self.direction == LEFT:
            base = BASE_SNAKE_HEAD_LEFT
        elif self.direction == RIGHT:
            base = BASE_SNAKE_HEAD_RIGHT

        head_poly = []
        for base_point in base:
            real_point = (base_point[0] + self.positions[0][0],
                          base_point[1] + self.positions[0][1])
            head_poly.append(real_point)

        pygame.draw.polygon(screen, self.head_color, head_poly)
        pygame.draw.polygon(screen, BORDER_COLOR, head_poly, 1)

    def reset(self) -> None:
        """Возвращает змейку в исходное состояние"""
        self.length = int(1)
        self.positions = [CENTER_CELL]
        self.next_direction = choice([UP, DOWN, RIGHT, LEFT])


def handle_keys(game_object) -> None:
    """Функция обработки действий пользователя"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and game_object.direction != DOWN:
                game_object.next_direction = UP
            elif event.key == pygame.K_DOWN and game_object.direction != UP:
                game_object.next_direction = DOWN
            elif event.key == pygame.K_LEFT and game_object.direction != RIGHT:
                game_object.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and game_object.direction != LEFT:
                game_object.next_direction = RIGHT
            elif event.key == pygame.K_KP_PLUS:  # Чит-код на длину змейки
                game_object.length += int(1)


def main() -> None:
    """Основная функция программы"""
    # Инициализация PyGame и создание экземпляров классов:
    pygame.init()
    apple = Apple()
    snake = Snake()

    # Основной цикл игры
    while True:
        clock.tick(SPEED)

        # Логика игры
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw()
        snake.draw()
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        # Обработка поедания яблока и себя самого
        if snake.head_position == apple.position:
            snake.length += int(1)
            apple.randomize_position()
        elif snake.head_position in snake.positions[1:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)

        pygame.display.update()


if __name__ == '__main__':
    main()
