import socket
import random
import string
import xml.etree.ElementTree as ET

FIRST_NAMES = ["Thandi", "Sipho", "Nandi", "Sibusiso", "Nomsa"]
LAST_NAMES = ["Dlamini", "Mthethwa", "Ngcobo", "Nkosi", "Shabalala"]
PROGRAMMES = ["BSc Computer Science", "Diploma in IT", "BSc Software Engineering"]
COURSES = ["Programming I", "Databases", "Networks", "Operating Systems", "Web Dev"]

def random_student_xml():
    name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
    student_id = "".join(random.choices(string.digits, k=8))
    programme = random.choice(PROGRAMMES)
    chosen_courses = random.sample(COURSES, k=3)
    root = ET.Element("ITStudent")
    ET.SubElement(root, "Name").text = name
    ET.SubElement(root, "StudentID").text = student_id
    ET.SubElement(root, "Programme").text = programme
    courses_el = ET.SubElement(root, "Courses")
    for c in chosen_courses:
        course_el = ET.SubElement(courses_el, "Course")
        ET.SubElement(course_el, "Title").text = c
        ET.SubElement(course_el, "Mark").text = str(random.randint(0, 100))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def producer_client(host="127.0.0.1", port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        for i in range(1, 6):  # produce 5 students
            xml_data = random_student_xml()
            s.sendall(xml_data)
            print(f"Sent student{i}.xml data")
            

if __name__ == "__main__":
    producer_client()