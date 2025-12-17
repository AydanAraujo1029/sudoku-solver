import pygame
import sudoku_generator
from sudoku_generator import *


def main():
    pygame.init()

    screen = pygame.display.set_mode((603, 670))
    num_font = pygame.font.Font(None, 80)
    sketch_font = pygame.font.Font(None, 40)
    welcome_font = pygame.font.Font(None, 70)
    play_font = pygame.font.Font(None, 50)
    board =[[0 for _ in range(9)] for _ in range(9)]
    new_board = [[0 for _ in range(9)] for _ in range(9)]
    generator = None
    sketched_board = [[None for _ in range(9)] for _ in range(9)]
    sketched_number = None
    button_font = pygame.font.Font(None, 50)





    def draw_grid():
        # draw horizontal lines
        for i in range(1, 10):
            if i == 3 or i == 6 or i==9:
                pygame.draw.line(
                    screen,
                    (0, 0, 0),
                    (0, i * 67),
                    (603, i * 67),
                    10
                )
            else:
                pygame.draw.line(
                    screen,
                    (0, 0, 0),
                    (0, i * 67),
                    (603, i * 67),
                    1
                )
        # draw vertical lines
        for i in range(1, 9):
            if i==3 or i == 6:
                pygame.draw.line(
                    screen,
                    (0, 0, 0),
                    (i * 67, 0),
                    (i * 67, 603),
                    10
                )
            else:
                pygame.draw.line(
                    screen,
                    (0, 0, 0),
                    (i * 67, 0),
                    (i * 67, 603),
                    1
                )

        num_surf = button_font.render("Reset", 0, "orange")
        num_rect = num_surf.get_rect(center=(155, 640.5))
        screen.blit(num_surf, num_rect)

        num_surf = button_font.render("Restart", 0, "orange")
        num_rect = num_surf.get_rect(center=(297.5, 640.5))
        screen.blit(num_surf, num_rect)

        num_surf = button_font.render("Exit", 0, "orange")
        num_rect = num_surf.get_rect(center=(450, 640.5))
        screen.blit(num_surf, num_rect)



    def insert_numbers():
        if generator is None:  # Check if generator is not initialized
            return
        count=-1
        row=-1
        for i in range(1, 10):
            row+=1
            count=-1
            for j in range(1, 10):
                count+=1
                num = generator[count][row]
                if num==0:
                    continue
                num_surf = num_font.render(str(num), 0, "black")
                num_rect = num_surf.get_rect(center=((i * 67 - 33.5), j*67-33.5))
                screen.blit(num_surf, num_rect)

            for i in range(9):
                for j in range(9):
                    num = sketched_board[i][j]
                    if num is not None:
                        num_surf = sketch_font.render(str(num), 0, "gray")
                        num_rect = num_surf.get_rect(
                            topleft=(i * 67 + 8, j * 67 + 8))  # Position at the top-left of the cell
                        screen.blit(num_surf, num_rect)

            for i in range(9):
                for j in range(9):
                    num = new_board[i][j]
                    if num != 0:
                        num_surf = num_font.render(str(num), 0, "Black")
                        num_rect = num_surf.get_rect(center = (i * 67 +33.5, j * 67 +33.5))
                        screen.blit(num_surf, num_rect)




    def welcome_screen():
        num_surf = welcome_font.render("Welcome to Soduku", 0, "black")
        num_rect = num_surf.get_rect(center=(300, 70))
        screen.blit(num_surf, num_rect)

        select_surf = welcome_font.render("Select Game Mode:", 0, "black")
        select_rect = select_surf.get_rect(center=(300, 300))
        screen.blit(select_surf, select_rect)

        easy_surf = play_font.render("Easy", 0, "orange")
        easy_rect = easy_surf.get_rect(center=(150, 450))
        screen.blit(easy_surf, easy_rect)

        medium_surf = play_font.render("Medium", 0, "orange")
        medium_rect = medium_surf.get_rect(center=(300, 450))
        screen.blit(medium_surf, medium_rect)

        hard_surf = play_font.render("Hard", 0, "orange")
        hard_rect = hard_surf.get_rect(center=(450, 450))
        screen.blit(hard_surf, hard_rect)

    def highlight_cell(x, y):
        rect = pygame.Rect(x * 67, y * 67, 67, 67)
        pygame.draw.rect(screen, "red", rect, 3)

    def is_game_complete():
        for i in range(9):
            for j in range(9):
                # Check if the cell is empty and editable in the generator
                if new_board[i][j] == 0 and generator[j][i] == 0:
                    return False  # Return False if there's still an empty editable cell
        return True

    def game_over():
        num_surf = welcome_font.render("Game Over:(", 0, "black")
        num_rect = num_surf.get_rect(center=(300, 180))
        screen.blit(num_surf, num_rect)

        num_surf = welcome_font.render("Restart", 0, "orange")
        num_rect = num_surf.get_rect(center=(297.5, 540.5))
        screen.blit(num_surf, num_rect)






    screen.fill("white")
    welcome_screen()

    running = True
    difficulty_chosen = False
    selected_cell=False
    prev_cell = None
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                (a,b) = event.pos



                if not difficulty_chosen:
                    a = a//50
                    b=b//50



                    if (a==4 or a==5 or a==6 or a==7) and (b==10 or b==11):
                        screen.fill("white")
                        welcome_screen()

                    if (a == 2 or a == 3) and (b == 8 or b == 9):  # Easy
                        generator = generate_sudoku(9, 2)
                        screen.fill("light blue")
                        draw_grid()
                        insert_numbers()
                        difficulty_chosen = True


                    elif (a == 4 or a == 5 or a == 6 or a == 7) and (b == 8 or b == 9):  # Medium
                        generator = generate_sudoku(9, 40)
                        screen.fill("light blue")
                        draw_grid()
                        insert_numbers()
                        difficulty_chosen = True
                    elif (a == 8 or a == 9) and (b == 8 or b == 9):  # Hard
                        generator = generate_sudoku(9, 50)
                        screen.fill("light blue")
                        draw_grid()
                        insert_numbers()
                        difficulty_chosen = True
                else:
                    a=a//67
                    b=b//67

                    if prev_cell:
                        prev_x, prev_y = prev_cell
                        screen.fill("light blue")
                        draw_grid()  # Re-draw the grid to remove the previous highlight
                        insert_numbers()

                        # Highlight the new cell
                    if b<9:
                        selected_cell = (a, b)
                        highlight_cell(a, b)

                    # Store the previous cell as the selected one
                    prev_cell = selected_cell

                    if(a==1 or a==2) and b==9:
                        new_board = [[0 for _ in range(9)] for _ in range(9)]


                    if(a==3 or a==4 or a ==5) and b==9:
                        screen.fill("white")
                        welcome_screen()

                        difficulty_chosen = False

                    if (a==6 or a==7) and b==9:
                        running = False


            if event.type == pygame.KEYDOWN:


                if selected_cell:  # Only allow input if a cell is selected
                    # Get the pressed key

                    x,y = selected_cell

                    key = event.key
                    if pygame.K_0 <= key <= pygame.K_9:
                        # Map key to number (0-9)
                        if generator[y][x]==0:


                            sketched_number = key - pygame.K_0


                            sketched_board[x][y] = sketched_number

                    if event.key == pygame.K_UP and y > 0:
                        y -= 1
                        selected_cell = (x, y)
                        highlight_cell(x, y)
                    if event.key == pygame.K_DOWN and y < 8:
                        y += 1
                        selected_cell = (x, y)
                        highlight_cell(x, y)
                    if event.key == pygame.K_LEFT and x > 0:
                        x -= 1
                        selected_cell = (x, y)
                        highlight_cell(x, y)
                    if event.key == pygame.K_RIGHT and x < 8:
                        x += 1
                        selected_cell = (x, y)
                        highlight_cell(x, y)




                    if event.key == pygame.K_RETURN and sketched_board[x][y] is not None:
                        new_board[x][y] = sketched_board[x][y]
                        sketched_board[x][y]= None




                        if is_game_complete():

                            screen.fill("white")
                            game_over()
                            difficulty_chosen = False















        if difficulty_chosen:
            screen.fill("light blue")
            draw_grid()
            insert_numbers()

            if selected_cell:
                x, y = selected_cell
                highlight_cell(x, y)






        pygame.display.flip()
        pygame.display.update()

if __name__ == "__main__":
    main()


