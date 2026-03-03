import io,time;

int old_x2 = 0;
int old_x  = 1;

while (true) {
    int x = old_x2 + old_x;
    println("%v", x);
    old_x2 = old_x;
    old_x = x;
    sleep(20);
}