import socket
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import List, Tuple

@dataclass
class ITStudent:
    name: str
    student_id: str
    programme: str
    courses: List[Tuple[str, int]] = field(default_factory=list)

    @property
    def average(self) -> float:
        return sum(mark for _, mark in self.courses) / len(self.courses)

    @property
    def passed(self) -> bool:
        return self.average >= 50

    @staticmethod
    def from_xml(xml_data: str) -> "ITStudent":
        root = ET.fromstring(xml_data)
        name = root.findtext("Name")
        student_id = root.findtext("StudentID")
        programme = root.findtext("Programme")
        courses = []
        for c in root.find("Courses").findall("Course"):
            title = c.findtext("Title")
            mark = int(c.findtext("Mark"))
            courses.append((title, mark))
        return ITStudent(name, student_id, programme, courses)


def consumer_server(host="127.0.0.1", port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"Consumer listening on {host}:{port}...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            while True:
                data = conn.recv(4096)
                if not data:
                    break
                xml_data = data.decode("utf-8")
                student = ITStudent.from_xml(xml_data)

                print("=" * 50)
                print(f"Student Name: {student.name}")
                print(f"Student ID:   {student.student_id}")
                print(f"Programme:    {student.programme}")
                print("Courses and Marks:")
                for title, mark in student.courses:
                    print(f"  - {title}: {mark}")
                print(f"Average:      {student.average:.2f}")
                print(f"Result:       {'PASS' if student.passed else 'FAIL'}")


if __name__ == "__main__":
    consumer_server()