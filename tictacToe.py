class Board:
    def __init__(self):
        self.board = [["-1" for _ in range(3)] for _ in range(3)]

    def printBoard(self):
        for row in self.board:
            print(' '.join(row))
        print()

    def checkWinner(self):
        # Check Row Win
        for i in range(3):
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "-1":
                return self.board[i][0]
            
        # Check Column Win
        for i in range(3):
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "-1":
                return self.board[0][i]
            
        # Check Diagonal Win
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "-1":
            return self.board[0][0]
        
        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "-1":
            return self.board[0][2]
        
        # Game not yet done
        for row in self.board:
            if "-1" in row:
                return None
            
        # Draw
        return "Draw"
    
    def dfsMinimax(self, is_X_turn):
        winner = self.checkWinner()

        if winner == 'X':
            return 1
        elif winner == 'O':
            return -1
        elif winner == "Draw":
            return 0
        
        if is_X_turn:
            best_score = -float('inf')
            for i in range(3):
                for j in range(3):
                    if self.board[i][j] == "-1":
                        self.board[i][j] = 'X'
                        score = self.dfsMinimax(False)
                        self.board[i][j] = "-1"
                        best_score = max(best_score, score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(3):
                for j in range(3):
                    if self.board[i][j] == "-1":
                        self.board[i][j] = 'O'
                        score = self.dfsMinimax(True)
                        self.board[i][j] = "-1"
                        best_score = min(best_score, score)
            return best_score
        

    def bestMove(self):
        best_score = -float('inf')
        move = None

        for i in range(3):
            for j in range(3):
                if self.board[i][j] == "-1":
                    self.board[i][j] = 'X'
                    score = self.dfsMinimax(False)
                    self.board[i][j] = "-1"
                    if score > best_score:
                        best_score = score
                        move = (i, j)
        return move


    def playGame(self):
        print("WELCOME TO TIC TAC TOE GAME\n")
        print("You are 'O' and AI is 'X'.\n")
        self.printBoard()

        while True:
            # Player turn
            while True:
                try:
                    row = int(input("Enter row (0-2): "))
                    col = int(input("Enter col (0-2): "))
                    if self.board[row][col] == "-1":
                        self.board[row][col] = 'O'
                        break
                    else:
                        print("That spot is taken, choose another.\n")
                except (ValueError, IndexError):
                    print("Invalid input, try again.\n")

            print("\nYour move:\n")
            self.printBoard()

            winner = self.checkWinner()
            if winner is not None:
                break

            # AI turn
            print("AI is thinking...\n")
            aiMove = self.bestMove()
            if aiMove:
                self.board[aiMove[0]][aiMove[1]] = 'X'
            print("AI move:\n")
            self.printBoard()

            winner = self.checkWinner()
            if winner is not None:
                break

        # Result
        if winner == "Draw":
            print("Game Drawn!")
        else:
            print(f"{winner} wins!")


if __name__ == "__main__":
    game = Board()
    game.playGame()
