import io, time; 

int MAX = 100;
int x   = 0;

while (x <= MAX) {
    print("\rLoading [%v%%]...", x);
    x+=1;
    sleep(100);
}