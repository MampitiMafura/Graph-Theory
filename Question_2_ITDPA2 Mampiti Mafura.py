import networkx as nx
import matplotlib.pyplot as plt

class ConnectionManager:
    def __init__(self):
        self.users = []
        self.connections = []

    def add_user(self, user):
        if user in self.users:
            print("User already exists.")
        else:
            self.users.append(user)
            print(f"{user} added.")

    def add_connection(self, user1, user2):
        if user1 not in self.users or user2 not in self.users:
            print("Both users must exist first.")
            return
        if [user1, user2] in self.connections or [user2, user1] in self.connections:
            print("Connection already exists.")
        else:
            self.connections.append([user1, user2])
            print(f"{user1} connected with {user2}.")

    def view_all_users(self):
        print("\nUsers:")
        for user in self.users:
            print("-", user)

    def view_all_connections(self):
        print("\nConnections:")
        for c in self.connections:
            print(f"{c[0]} ? {c[1]}")

    def display_graph(self):
        G = nx.Graph()
        G.add_nodes_from(self.users)
        G.add_edges_from(self.connections)
        nx.draw(G, with_labels=True, node_color="lightblue", node_size=1500)
        plt.show()


def main():    #MAIN MENU
    manager = ConnectionManager()
    while True:
        print("\n1. Add User")
        print("2. Add Connection")
        print("3. View All Users")
        print("4. View All Connections")
        print("5. Show Graph")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            user = input("Enter username: ")
            manager.add_user(user)
        elif choice == "2":
            u1 = input("First user: ")
            u2 = input("Second user: ")
            manager.add_connection(u1, u2)
        elif choice == "3":
            manager.view_all_users()
        elif choice == "4":
            manager.view_all_connections()
        elif choice == "5":
            manager.display_graph()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()  #RUNNING THE CODE

