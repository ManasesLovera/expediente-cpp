#include <iostream>

struct Ticket {
    Ticket() = default;
    Ticket(const Ticket&) = delete;
    Ticket(Ticket&&) = delete;
};

Ticket make_ticket() {
    return Ticket{};
}

int main() {
    [[maybe_unused]] Ticket t = make_ticket();
    std::cout << "ticket ready\n";
}
