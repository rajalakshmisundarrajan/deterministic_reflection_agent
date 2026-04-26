import json

class ReflectionAgent:
    def __init__(self, tree_file):
        with open(tree_file, 'r') as f:
            data = json.load(f)

        self.nodes = {node['id']: node for node in data['nodes']}
        self.state = {
            "answers": {},
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"self": 0, "others": 0}
        }

    def get_dominant(self, axis):
        return max(self.state[axis], key=self.state[axis].get)

    def apply_signal(self, signals):
        if not signals:
            return
        for signal in signals:
            axis, value = signal.split(":")
            if axis in self.state:
                self.state[axis][value] += 1

    def interpolate(self, text):
        for key, value in self.state["answers"].items():
            text = text.replace(f"{{{key}.answer}}", value)

        text = text.replace("{axis1.dominant}", self.get_dominant("axis1"))
        text = text.replace("{axis2.dominant}", self.get_dominant("axis2"))
        text = text.replace("{axis3.dominant}", self.get_dominant("axis3"))

        return text

    def find_next(self, current_id):
        for node in self.nodes.values():
            if node.get("parentId") == current_id:
                return node
        return None

    def run(self):
        current = self.nodes["START"]

        while current:
            node_type = current["type"]

            if node_type == "start":
                print("\n" + current["text"])

                current = self.find_next(current["id"])

            elif node_type == "question":
                print("\n" + self.interpolate(current["text"]))
                for i, opt in enumerate(current["options"], 1):
                    print(f"{i}. {opt}")

                choice = int(input("Choose option: ")) - 1
                answer = current["options"][choice]

                self.state["answers"][current["id"]] = answer

                self.apply_signal(current.get("signal"))

                current = self.find_next(current["id"])

            elif node_type == "decision":
                prev_id = current["parentId"]
                answer = self.state["answers"].get(prev_id)

                for rule in current["rules"]:
                    cond, target = rule.split(":")
                    values = cond.replace("answer=", "").split("|")

                    if answer in values:
                        current = self.nodes[target]
                        break

            elif node_type == "reflection":
                condition = current.get("condition")

                if condition:
                    axis, value = condition.split("=")
                    if self.get_dominant(axis.split(".")[0]) != value:
                        current = self.find_next(current["id"])
                        continue

                print("\n" + self.interpolate(current["text"]))
                input("Press Enter to continue...")

                current = self.find_next(current["id"])

            elif node_type == "bridge":
                print("\n" + current["text"])
                target = current.get("target")
                current = self.nodes[target]

            elif node_type == "summary":
                print("\n--- SUMMARY ---")
                print(self.interpolate(current["text"]))
                current = self.find_next(current["id"])

            elif node_type == "end":
                print("\n" + current["text"])
                break


if __name__ == "__main__":
    agent = ReflectionAgent("reflection_tree.json")
    agent.run()