#include <filesystem>
#include <fstream>
#include <iostream>

namespace fs = std::filesystem;

int main() {
    fs::create_directory("report");
    std::ofstream("report/notes.txt") << "C++17";

    for (const auto& entry : fs::directory_iterator("report")) {
        std::cout << entry.path().filename() << " "
                  << entry.file_size() << " bytes\n";
    }
}
