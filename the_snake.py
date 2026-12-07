from random import choice, randint

import pygame

# Константы для размеров поля, сетки:
SCREEN_WIDTH: int = 640
SCREEN_HEIGHT: int = 480
GRID_SIZE: int = 32
CENTER_CELL: tuple[int, int] = (SCREEN_WIDTH // GRID_SIZE // 2 * GRID_SIZE,
                                SCREEN_HEIGHT // GRID_SIZE // 2 * GRID_SIZE)
# Скорость движения змейки:
SPEED: int = 11


def scale_polygon(
        points: list[tuple[int, int]],
        grid_base: int = 20
) -> list[tuple[int, int]]:
    """Масштабирует координаты полигона под текущий размер сетки"""
    scale = GRID_SIZE / grid_base
    return [(round(x * scale), round(y * scale)) for x, y in points]


# Константы для базовых полигонов
BASE_SNAKE_HEAD_UP: list[tuple[int, int]] = scale_polygon([
    (0, 20), (10, 0), (11, 0), (20, 20),
    (19, 20), (11, 16), (10, 16), (1, 20)])
BASE_SNAKE_HEAD_DOWN: list[tuple[int, int]] = scale_polygon([
    (0, 0), (10, 20), (11, 20), (20, 0),
    (19, 0), (11, 5), (10, 5), (1, 0)])
BASE_SNAKE_HEAD_LEFT: list[tuple[int, int]] = scale_polygon([
    (20, 20), (0, 11), (0, 10), (20, 0),
    (20, 1), (16, 10), (16, 11), (20, 19)])
BASE_SNAKE_HEAD_RIGHT: list[tuple[int, int]] = scale_polygon([
    (0, 0), (20, 10), (20, 11), (0, 20),
    (0, 19), (5, 11), (5, 10), (0, 1)])
BASE_APPLE: list[tuple[int, int]] = scale_polygon([
    (0, 10), (7, 7), (10, 0), (11, 0), (14, 7),
    (20, 10), (20, 11), (14, 14), (11, 20),
    (10, 20), (7, 14), (0, 11)])
BASE_BAD_APPLE: list[tuple[int, int]] = scale_polygon([
    (3, 3), (10, 6), (11, 6), (18, 3), (15, 10), (15, 11), (18, 18),
    (11, 15), (10, 15), (3, 18), (6, 11), (6, 10), (3, 3)])
BASE_ROCK: list[tuple[int, int]] = scale_polygon([
    (5, 18), (15, 18), (17, 15), (16, 12), (14, 9),
    (11, 6), (9, 6), (6, 9), (4, 12), (3, 15)])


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

# Цвет плохого яблока - фиолетовый:
BAD_APPLE_COLOR: tuple[int, int, int] = (121, 67, 191)

# Цвет скалы - серый:
ROCK_COLOR: tuple[int, int, int] = (128, 128, 128)

# Цвет змейки - зеленый, головы - желтый:
SNAKE_COLOR: tuple[int, int, int] = (0, 255, 0)
SNAKE_HEAD_COLOR: tuple[int, int, int] = (255, 255, 0)

# Цвет объектов по умлочанию
BASE_COLOR: tuple[int, int, int] = (255, 255, 255)

# Для успешного прохождения test_elements_exist
GRID_WIDTH: int = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT: int = SCREEN_HEIGHT // GRID_SIZE

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


class GameObject:
    """Общий класс для всех объектов игры"""

    def __init__(
            self,
            body_color: tuple[int, int, int] = BASE_COLOR,
            position: tuple[int, int] = CENTER_CELL
    ) -> None:
        self.body_color = body_color
        self.position = position

    def draw(self) -> None:
        """Функция отрисовки объекта"""
        """Должна быть переопределена в дочерних классах"""
        raise NotImplementedError


class Snake(GameObject):
    """Класс игрового объекта Snake"""

# 1.
# reset здесь вызывать нельзя, потому что будет нарушено ТЗ:
# змейка начинает движение вправо.
# При reset направление выбирается случайным образом.
    def __init__(
            self,
            body_color: tuple[int, int, int] = SNAKE_COLOR
    ) -> None:
        super().__init__(body_color)
        self.head_color = SNAKE_HEAD_COLOR
        self.length: int = 1
        self.positions = [CENTER_CELL]
        self.direction = RIGHT
        self.next_direction: tuple[int, int] | None = None
        self.last: tuple[int, int] | None = None

    @property
    def head_position(self) -> tuple[int, int]:
        """Получение координат головы змейки"""
        return self.positions[0]

    def get_head_position(self) -> tuple[int, int]:
        """Для успешного прохождения test_snake_attributes"""
        return self.positions[0]

    def move(self) -> None:
        """Реализация движения змейки"""
        head_x, head_y = self.head_position
        direction_x, direction_y = self.direction

        # Расчет нового x для головы и обработка выхода за границы экрана
        next_x = (head_x + (direction_x * GRID_SIZE)) % SCREEN_WIDTH

        # Расчет нового y для головы и обработка выхода за границы экрана
        next_y = (head_y + (direction_y * GRID_SIZE)) % SCREEN_HEIGHT

        # Добавление новой головы
        self.positions.insert(0, (next_x, next_y))

        # Проверка длины змейки и корректировка
        for _ in range(len(self.positions) - self.length):
            self.positions.pop()

    def update_direction(self) -> None:
        """Метод обновления направления после нажатия на кнопку"""
        if self.next_direction:
            self.direction = self.next_direction
        self.next_direction = None

    def draw(self) -> None:
        """Отрисовка змейки"""
        # Отрисовка тела
        for cell in self.positions[1:]:
            rect = (pygame.Rect(cell, (GRID_SIZE, GRID_SIZE)))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

        # Отрисовка головы в зависимости от направления движения
# 2.
# В моей реализации голова змейки поворачивается
# в зависимости от направления движения. Данный код
# обеспечивает корректность работы такой логики.
# Писать полноценную функцию автоматического поворота нецелесоообразно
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
        self.direction = self.next_direction


class Apple(GameObject):
    """Класс игрового объекта Apple"""

    def __init__(
            self,
            body_color: tuple[int, int, int] = APPLE_COLOR,
            polygon: list[tuple] = BASE_APPLE
    ) -> None:
        super().__init__(body_color)
        self.randomize_position(occupied=[CENTER_CELL])
        self.polygon = polygon

    def randomize_position(
            self,
            occupied: list[tuple[int, int]]
    ) -> None:
        """Расчет случайного положения объекта"""
        while True:
            random_x = randint(0, (SCREEN_WIDTH - GRID_SIZE) // GRID_SIZE)
            pos_x = random_x * GRID_SIZE

            random_y = randint(0, (SCREEN_HEIGHT - GRID_SIZE) // GRID_SIZE)
            pos_y = random_y * GRID_SIZE

            next_position = (pos_x, pos_y)

            if next_position in occupied:
                continue
            else:
                break

        self.position = next_position

    def draw(self) -> None:
        """Отрисовка положения яблока"""
# 3.
# Данный метод нельзя реализовать в базовом GameObject.
# Это противоречит ТЗ и логике отрисовки
# дочерних объектов BadApple и Rock.
# Код данного метода не повторяется ни разу,
# в том числе в дочерних классах, а в Snake
# он реализован несколько иначе.
        # Расчет новых координат полигона
        poly = [(self.position[0] + point[0], self.position[1] + point[1])
                for point in self.polygon]
        # Отрисовка яблока
        pygame.draw.polygon(screen, self.body_color, poly)
        # Отрисовка границы
        pygame.draw.polygon(screen, BORDER_COLOR, poly, 1)


class BadApple(Apple):
    """Класс игрового объекта BadApple"""

    def __init__(
            self,
            body_color: tuple[int, int, int] = BAD_APPLE_COLOR,
            polygon: list[tuple] = BASE_BAD_APPLE
    ) -> None:
        super().__init__(body_color, polygon)


class Rock(Apple):
    """Класс игрового объекта Rock"""

    def __init__(
            self,
            body_color: tuple[int, int, int] = ROCK_COLOR,
            polygon: list[tuple] = BASE_ROCK
    ) -> None:
        super().__init__(body_color, polygon)


def handle_keys(game_object: Snake) -> None:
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
            # Чит-коды на длину змейки
            elif event.key == pygame.K_KP_PLUS:
                game_object.length += 1
            elif event.key == pygame.K_KP_MINUS and game_object.length > 1:
                game_object.length -= 1


def main() -> None:
    """Основная функция программы"""
    # Инициализация PyGame и создание экземпляров классов:
    pygame.init()
    apple = Apple()
    snake = Snake()
    bad_apple = BadApple()
    rock = Rock()

    # Основной цикл игры
    while True:
        clock.tick(SPEED)

        # Логика игры
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw()
        bad_apple.draw()
        rock.draw()
        snake.draw()
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        # Обработка столкновения змейки с объектами
        if snake.head_position == apple.position:
            snake.length += 1
            apple.randomize_position(
                occupied=snake.positions + [bad_apple.position, rock.position])
        elif snake.head_position == bad_apple.position:
            if snake.length > 1:
                snake.length -= 1
            bad_apple.randomize_position(
                occupied=snake.positions + [apple.position, rock.position])
        elif (
            snake.head_position == rock.position
            or snake.head_position in snake.positions[1:]
        ):
            snake.reset()
            rock.randomize_position(occupied=snake.positions)
            apple.randomize_position(
                occupied=snake.positions + [rock.position])
            bad_apple.randomize_position(
                occupied=snake.positions + [apple.position, rock.position])

        pygame.display.update()


if __name__ == '__main__':
    main()
