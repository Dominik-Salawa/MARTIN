import io;

int x = 0;
int y = 0;

while (x != 75) {
    x += 15;
    y = x + 15;
}

println("x: %v | y: %v", x, y);