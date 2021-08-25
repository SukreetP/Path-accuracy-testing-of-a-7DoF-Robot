#include<iostream>
#include<string>
#include "socket_server.cpp"

int main() {
	char ch = udp_server();
	std::cout << "Out:" << ch;
	return 0;
}