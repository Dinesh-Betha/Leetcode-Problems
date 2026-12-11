class MyCircularDeque:

    def __init__(self, k: int):
        self.size = k
        self.deque = [0] * k
        self.front = -1
        self.rear = -1
        self.count = 0

    def insertFront(self, value: int) -> bool:
        if self.count == self.size:
            return False

        if self.count == 0:
            self.front = 0
            self.rear = 0
        else:
            self.front = (self.front - 1) % self.size

        self.deque[self.front] = value
        self.count += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.count == self.size:
            return False

        if self.count == 0:
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size

        self.deque[self.rear] = value
        self.count += 1
        return True

    def deleteFront(self) -> bool:
        if self.count == 0:
            return False

        if self.count == 1:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        self.count -= 1
        return True

    def deleteLast(self) -> bool:
        if self.count == 0:
            return False

        if self.count == 1:
            self.front = -1
            self.rear = -1
        else:
            self.rear = (self.rear - 1) % self.size

        self.count -= 1
        return True

    def getFront(self) -> int:
        if self.count == 0:
            return -1
        return self.deque[self.front]

    def getRear(self) -> int:
        if self.count == 0:
            return -1
        return self.deque[self.rear]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size