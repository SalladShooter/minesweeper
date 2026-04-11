import sys
from board import gen_board, print_board
from PySide6 import QtCore, QtWidgets, QtGui
from PySide6.QtCore import Qt

class Board(QtWidgets.QWidget):
    def __init__(self,width,height,board):
        super().__init__()

        self.board = board
        self.layout = QtWidgets.QVBoxLayout(self)
        self.canvas = QtGui.QPixmap(width,height)
        self.canvas.fill(Qt.black)
        self.label = QtWidgets.QLabel()
        self.label.setPixmap(self.canvas)
        self.layout.addWidget(self.label)
        rows = len(self.board)
        cols = len(self.board[0])
        size = width/cols
        total_height = (height-rows*size)/2
        for row in range(rows):
            for col in range(cols):
                self.draw_square(col*size,row*size+total_height,size,size,row,col)

    def draw_square(self, x, y, width, height, row, col):
        painter = QtGui.QPainter(self.canvas)
        painter.setPen(QtCore.Qt.GlobalColor.black)
        painter.setBrush(QtCore.Qt.GlobalColor.gray)
        painter.drawRect(x,y,width,height)

        painter.setPen(QtCore.Qt.GlobalColor.black)
        font = painter.font()
        font.setPointSize(int(width/3))
        painter.setFont(font)

        rect = QtCore.QRectF(x,y,width,height)
        if self.board[row][col] == 9:
            painter.drawText(rect, Qt.AlignCenter, '*')
        else:
            painter.drawText(rect, Qt.AlignCenter, str(self.board[row][col]))
        painter.end()
        self.label.setPixmap(self.canvas)

if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    board = gen_board(30,16,99)
    #print_board(board)
    main = Board(1080,720,board)
    main.show()
    for row in board:
        for col in row:
            pass

    sys.exit(app.exec())
