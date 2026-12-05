#include <iostream>
#include "config.h"

void add_user();

int main() {
    add_user();
    std::cout << "max users: " << max_users << "\n";
}
