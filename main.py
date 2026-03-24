#Geometric Algorithms Project

#-----------------------------------------
#Chans Algorithm
# import matplotlib.pyplot as plt
# import numpy as np
# import math
# import tkinter as tk

# def orientation(p, q, r):
#     val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#     if val == 0:
#         return 0
#     return 1 if val > 0 else 2

# def graham_scan(points):
#     def graham_scan_helper(points):
#         hull = []

#         for point in points:
#             while len(hull) >= 2 and orientation(hull[-2], hull[-1], point) != 2:
#                 hull.pop()
#             hull.append(point)
#             draw_convex_hull(points, hull, step=True)  # Draw step-by-step

#         return hull

#     points.sort(key=lambda point: (point[0], point[1]))
#     upper_hull = graham_scan_helper(points)
#     lower_hull = graham_scan_helper(points[::-1])

#     return upper_hull[:-1] + lower_hull[:-1]

# def chan_algorithm(points):
#   #This function divides the points into chunks
#     def divide_points(points, k):
#         return [points[i:i+k] for i in range(0, len(points), k)]

#     def merge_convex_hulls(hulls):
#         while len(hulls) > 1:
#             new_hulls = []
#             for i in range(0, len(hulls), 2):
#                 if i + 1 < len(hulls):
#                     merged_hull = graham_scan(hulls[i] + hulls[i + 1])
#                     new_hulls.append(merged_hull)
#                 else:
#                     new_hulls.append(hulls[i])
#             hulls = new_hulls
#             draw_convex_hull(points, hulls[0], step=True)  # Draw step-by-step

#         return hulls[0]

#     # Choose a value for k (chunk size)
#     k = int(math.sqrt(len(points)))
#     if k < 2:
#         k = 2

#     chunks = divide_points(points, k)
#     hulls = []

#     for chunk in chunks:
#         sorted_chunk = graham_scan(chunk)
#         hulls.append(sorted_chunk)
#         draw_convex_hull(points, hulls, step=True)  # Draw step-by-step

#     final_hull = merge_convex_hulls(hulls)
#     draw_convex_hull(points, final_hull, step=False)  # Draw the final convex hull
#     return final_hull

# def read_points_from_file(filename):
#     with open(filename, 'r') as file:
#         lines = file.readlines()
#         points = [tuple(map(int, line.strip().split())) for line in lines]
#     return points

# def draw_convex_hull(points, hull_points, step=False):
#     plt.clf()  # Clear the plot for the next step

#     x = [point[0] for point in points]
#     y = [point[1] for point in points]

#     plt.scatter(x, y, color='blue', marker='o', label='Points')

#     hull_x = [point[0] for point in hull_points]
#     hull_y = [point[1] for point in hull_points]

#     plt.plot(hull_x + [hull_x[0]], hull_y + [hull_y[0]], color='red', linestyle='-', linewidth=2, label='Convex Hull')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.title('Chan\'s Convex Hull Algorithm')
#     plt.legend()

#     if step:
#         plt.pause(1)
#         plt.draw()
#     else:
#         plt.show()

# def main():
#     root = tk.Tk()
#     root.title("Chan's Convex Hull")

#     # Read points from a file (replace 'ChansConvexHullAlgorithm.txt' with your file name)
#     points = read_points_from_file('ChansConvexHullAlgorithm.txt')

#     def add_point():
#         x_val = int(entry_x.get())
#         y_val = int(entry_y.get())
#         points.append((x_val, y_val))
#         canvas.create_oval(x_val - 3, y_val - 3, x_val + 3, y_val + 3, fill='blue')
#         entry_x.delete(0, 'end')
#         entry_y.delete(0, 'end')

#         # Recalculate convex hull and redraw
#         hull_points = chan_algorithm(points)

#     def run_algorithm():
#         hull_points = chan_algorithm(points)

#     canvas = tk.Canvas(root, width=400, height=400)
#     canvas.pack()

#     label_x = tk.Label(root, text="X:")
#     label_x.pack()

#     entry_x = tk.Entry(root)
#     entry_x.pack()

#     label_y = tk.Label(root, text="Y:")
#     label_y.pack()

#     entry_y = tk.Entry(root)
#     entry_y.pack()

#     button_add = tk.Button(root, text="Add Point", command=add_point)
#     button_add.pack()

#     button_run = tk.Button(root, text="Run Algorithm", command=run_algorithm)
#     button_run.pack()

#     root.mainloop()

# if __name__ == "__main__":
#     main()

# #-----------------------------------------------

#Andrew's Monotone Chain Algorithm(Extra Approach)

# import tkinter as tk
# import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import time

# def andrews_monotone_chain(points):
#     def orientation(p, q, r):
#         val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#         if val == 0:
#             return 0
#         return 1 if val > 0 else 2

#     def build_hull(sorted_points):
#         hull = []

#         for point in sorted_points:
#             while len(hull) >= 2 and orientation(hull[-2], hull[-1], point) != 2:
#                 hull.pop()
#                 draw_convex_hull(points, hull, step=True)  # Draw step-by-step
#             hull.append(point)
#             draw_convex_hull(points, hull, step=True)  # Draw step-by-step

#         return hull

#     points.sort(key=lambda point: (point[0], point[1]))
#     upper_hull = build_hull(points)
#     lower_hull = build_hull(points[::-1])

#     return upper_hull[:-1] + lower_hull[:-1]

# def read_points_from_file(filename):
#     with open(filename, 'r') as file:
#         lines = file.readlines()
#         points = [tuple(map(int, line.strip().split())) for line in lines]
#     return points

# def draw_convex_hull(points, hull_points, step=False):
#     x = [point[0] for point in points]
#     y = [point[1] for point in points]

#     plt.scatter(x, y, color='blue', marker='o', label='Points')

#     hull_x = [point[0] for point in hull_points]
#     hull_y = [point[1] for point in hull_points]

#     plt.plot(hull_x + [hull_x[0]], hull_y + [hull_y[0]], color='red', linestyle='-', linewidth=2, label='Convex Hull')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.title('Andrew\'s Monotone Chain Convex Hull Algorithm')
#     plt.legend()

#     if step:
#         plt.pause(1)
#         plt.clf()  # Clear the plot for the next step
#     else:
#         plt.show()

# def main():
#     root = tk.Tk()
#     root.title("Andrew's Monotone Chain Convex Hull")

#     # Read points from a file (replace 'lineInt.txt' with your file name)
#     points = read_points_from_file('AndrewMonotone.txt')

#     def add_point():
#         x_val = int(entry_x.get())
#         y_val = int(entry_y.get())
#         points.append((x_val, y_val))
#         canvas.create_oval(x_val - 3, y_val - 3, x_val + 3, y_val + 3, fill='blue')
#         entry_x.delete(0, 'end')
#         entry_y.delete(0, 'end')

#     def run_algorithm():
#         hull_points = andrews_monotone_chain(points)
#         draw_convex_hull(points, hull_points, step=False)

#     canvas = tk.Canvas(root, width=400, height=400)
#     canvas.pack()

#     label_x = tk.Label(root, text="X:")
#     label_x.pack()

#     entry_x = tk.Entry(root)
#     entry_x.pack()

#     label_y = tk.Label(root, text="Y:")
#     label_y.pack()

#     entry_y = tk.Entry(root)
#     entry_y.pack()

#     button_add = tk.Button(root, text="Add Point", command=add_point)
#     button_add.pack()

#     button_run = tk.Button(root, text="Run Algorithm", command=run_algorithm)
#     button_run.pack()

#     root.mainloop()

# if __name__ == "__main__":
#     main()

#------------------------------------

#Brute force (Passed)

# import tkinter as tk
# import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
# import time

# def orientation(p, q, r):
#     val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#     if val == 0:
#         return 0
#     return 1 if val > 0 else 2

# def on_segment(p, q, r):
#     return (q[0] <= max(p[0], r[0]) and q[0] >= min(p[0], r[0]) and
#             q[1] <= max(p[1], r[1]) and q[1] >= min(p[1], r[1]))

# def brute_force_convex_hull(points):
#     n = len(points)
#     convex_hull = []

#     for i in range(n):
#         for j in range(i + 1, n):
#             for k in range(n):
#                 if k != i and k != j:
#                     triplet = [points[i], points[j], points[k]]
#                     is_convex_hull = True

#                     for p in points:
#                         if p not in triplet and orientation(triplet[0], triplet[1], p) != 2:
#                             is_convex_hull = False
#                             break

#                     if is_convex_hull:
#                         # Check if the triplet is not already in the convex hull
#                         if triplet not in convex_hull and [triplet[1], triplet[0], triplet[2]] not in convex_hull:
#                             convex_hull.append(triplet)

#     return convex_hull

# class ConvexHullApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Brute Force Convex Hull Visualization")

#         self.fig, self.ax = plt.subplots(figsize=(5, 5))
#         self.canvas = FigureCanvasTkAgg(self.fig, master=root)
#         self.canvas_widget = self.canvas.get_tk_widget()
#         self.canvas_widget.pack()

#         self.points = []
#         self.convex_hull = []

#         self.label = tk.Label(root, text="Enter points (x, y):")
#         self.label.pack()

#         self.entry = tk.Entry(root)
#         self.entry.pack()

#         self.submit_button = tk.Button(root, text="Add Point", command=self.add_point)
#         self.submit_button.pack()

#         self.load_button = tk.Button(root, text="Load Points from File", command=self.load_points_from_file)
#         self.load_button.pack()

#         self.compute_button = tk.Button(root, text="Compute Convex Hull", command=self.compute_convex_hull)
#         self.compute_button.pack()

#     def add_point(self):
#         try:
#             x, y = map(int, self.entry.get().split(','))
#             self.points.append((x, y))
#             self.ax.plot(x, y, 'bo')
#             self.canvas.draw()
#         except ValueError:
#             pass

#     def load_points_from_file(self):
#         file_path = tk.filedialog.askopenfilename(title="Select Points File", filetypes=[("Text Files", "*.txt")])
#         if file_path:
#             with open(file_path, 'r') as file:
#                 for line in file:
#                     try:
#                         x, y = map(int, line.strip().split(','))
#                         self.points.append((x, y))
#                         self.ax.plot(x, y, 'bo')
#                         self.canvas.draw()
#                     except ValueError:
#                         pass

#     def compute_convex_hull(self):
#         if len(self.points) >= 3:
#             self.convex_hull = brute_force_convex_hull(self.points)

#             for triplet in self.convex_hull:
#                 for i in range(3):
#                     x1, y1 = triplet[i]
#                     x2, y2 = triplet[(i + 1) % 3]
#                     edge = [x1, y1, x2, y2]

#                     is_convex_hull_edge = False
#                     for t in self.convex_hull:
#                         for e in [
#                             [t[0][0], t[0][1], t[1][0], t[1][1]],
#                             [t[1][0], t[1][1], t[2][0], t[2][1]],
#                             [t[2][0], t[2][1], t[0][0], t[0][1]],
#                         ]:
#                             if edge == e:
#                                 is_convex_hull_edge = True
#                                 break

#                     if is_convex_hull_edge:
#                         self.ax.plot([x1, x2], [y1, y2], 'g-')  # Convex hull edges in green
#                     else:
#                         self.ax.plot([x1, x2], [y1, y2], 'r-')  # Other edges in red
#                     self.canvas.draw()
#                     self.root.update_idletasks()
#                     time.sleep(1)  # Pause for 1 second between steps

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = ConvexHullApp(root)
#     root.mainloop()

#------------------------------------------------

#Line Segments intersection using polygon test method(GUI BASED)

#Best polygon test
# import tkinter as tk
# import matplotlib.pyplot as plt
# import time

# def orientation(p, q, r):
#     val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#     if val == 0:
#         return 0
#     return 1 if val > 0 else 2

# def on_segment(p, q, r):
#     return (q[0] <= max(p[0], r[0]) and q[0] >= min(p[0], r[0]) and
#             q[1] <= max(p[1], r[1]) and q[1] >= min(p[1], r[1]))

# def do_intersect(p1, q1, p2, q2):
#     o1 = orientation(p1, q1, p2)
#     o2 = orientation(p1, q1, q2)
#     o3 = orientation(p2, q2, p1)
#     o4 = orientation(p2, q2, q1)

#     if o1 != o2 and o3 != o4:
#         return True

#     if o1 == 0 and on_segment(p1, p2, q1):
#         return True
#     if o2 == 0 and on_segment(p1, q2, q1):
#         return True
#     if o3 == 0 and on_segment(p2, p1, q2):
#         return True
#     if o4 == 0 and on_segment(p2, q1, q2):
#         return True

#     return False

# def draw_line_segment(p1, q1, p2, q2, label1, label2):
#     plt.plot([p1[0], q1[0]], [p1[1], q1[1]], color='blue', label=label1)
#     plt.scatter([p1[0], q1[0]], [p1[1], q1[1]], color='blue')
#     plt.pause(1)  # Pause for 1 second

#     plt.plot([p2[0], q2[0]], [p2[1], q2[1]], color='green', label=label2)
#     plt.scatter([p2[0], q2[0]], [p2[1], q2[1]], color='green')
#     plt.pause(1)  # Pause for 1 second

# def draw_intersection_result(intersect):
#     if intersect:
#         plt.title('Line Segments Intersect (Polygon Test Method)')
#     else:
#         plt.title('Line Segments Do Not Intersect (Polygon Test Method)')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.legend()
#     plt.show()

# def main():
#     p1 = (1, 1)
#     q1 = (4, 4)
#     p2 = (1, 4)
#     q2 = (4, 1)

#     plt.scatter(*zip(p1, q1, p2, q2), color='red', marker='o', label='Endpoints')

#     draw_line_segment(p1, q1, p2, q2, 'Line Segment 1', 'Line Segment 2')

#     intersect = do_intersect(p1, q1, p2, q2)
#     draw_intersection_result(intersect)

# if __name__ == "__main__":
#     main()

#--------------------------------------------------

#Line segments intersection using determinant or cross product method(GUI BASED)

#Best cross product
# import tkinter as tk
# import matplotlib.pyplot as plt
# import time

# def orientation(p, q, r):
#     val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#     if val == 0:
#         return 0  # Collinear
#     return 1 if val > 0 else 2  # Clockwise or Counterclockwise

# def on_segment(p, q, r):
#     return min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(
#         p[1], q[1]) <= r[1] <= max(p[1], q[1])

# def do_intersect(p1, q1, p2, q2):
#     o1 = orientation(p1, q1, p2)
#     o2 = orientation(p1, q1, q2)
#     o3 = orientation(p2, q2, p1)
#     o4 = orientation(p2, q2, q1)

#     if (o1 != o2 and o3 != o4) or (o1 == 0 and on_segment(p1, p2, q1)) or (
#         o2 == 0 and on_segment(p1, q2, q1)) or (o3 == 0 and on_segment(
#             p2, p1, q2)) or (o4 == 0 and on_segment(p2, q1, q2)):
#         return True

#     return False

# def on_segment(p, q, r):
#     return min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(
#         p[1], q[1]) <= r[1] <= max(p[1], q[1])

# def draw_line_segment(p1, q1, p2, q2, label1, label2):
#     plt.plot([p1[0], q1[0]], [p1[1], q1[1]],
#              color='blue', label=label1)
#     plt.scatter([p1[0], q1[0]], [p1[1], q1[1]], color='blue')
#     plt.pause(1)  # Pause for 1 second

#     plt.plot([p2[0], q2[0]], [p2[1], q2[1]],
#              color='green', label=label2)
#     plt.scatter([p2[0], q2[0]], [p2[1], q2[1]], color='green')
#     plt.pause(1)  # Pause for 1 second

# def draw_intersection_result(intersect):
#     if intersect:
#         plt.title('Line Segments Intersect (Determinant/Cross Product Method)')
#     else:
#         plt.title(
#             'Line Segments Do Not Intersect (Determinant/Cross Product Method)')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.legend()
#     plt.show()

# def main():
#     p1 = (1, 1)
#     q1 = (4, 4)
#     p2 = (1, 4)
#     q2 = (4, 1)

#     plt.scatter(*zip(p1, q1, p2, q2), color='red', marker='o', label='Endpoints')

#     draw_line_segment(p1, q1, p2, q2, 'Line Segment 1', 'Line Segment 2')

#     intersect = do_intersect(p1, q1, p2, q2)
#     draw_intersection_result(intersect)

# if __name__ == "__main__":
#     main()

#--------------------------------------------------------

#Intersection using Area test method(GUI BASED)

#Best Area test
# import tkinter as tk
# import matplotlib.pyplot as plt
# import time

# def area(p, q, r):
#     return (q[1] - p[1]) * (r[0] - q[0]) - (r[1] - q[1]) * (q[0] - p[0])

# def on_segment(p, q, r):
#     return min(p[0], r[0]) <= q[0] <= max(p[0], r[0]) and min(p[1], r[1]) <= q[1] <= max(p[1], r[1])

# def do_intersect(p1, q1, p2, q2):
#     # Check if the endpoints of line segment 2 are on different sides of line segment 1
#     o1 = area(p1, q1, p2)
#     o2 = area(p1, q1, q2)
#     o3 = area(p2, q2, p1)
#     o4 = area(p2, q2, q1)

#     if (o1 > 0 and o2 < 0) or (o1 < 0 and o2 > 0) and (o3 > 0 and o4 < 0) or (o3 < 0 and o4 > 0):
#         return True

#     # Check if the endpoints of line segment 1 are collinear and on segment 2
#     if o1 == 0 and on_segment(p1, p2, q1):
#         return True
#     if o2 == 0 and on_segment(p1, q2, q1):
#         return True
#     if o3 == 0 and on_segment(p2, p1, q2):
#         return True
#     if o4 == 0 and on_segment(p2, q1, q2):
#         return True

#     return False

# def on_segment(p, q, r):
#     return min(p[0], r[0]) <= q[0] <= max(p[0], r[0]) and min(p[1], r[1]) <= q[1] <= max(p[1], r[1])

# def draw_line_segment(p1, q1, p2, q2, label1, label2):
#     plt.plot([p1[0], q1[0]], [p1[1], q1[1]],
#              color='blue', label=label1)
#     plt.scatter([p1[0], q1[0]], [p1[1], q1[1]], color='blue')
#     plt.pause(1)  # Pause for 1 second

#     plt.plot([p2[0], q2[0]], [p2[1], q2[1]],
#              color='green', label=label2)
#     plt.scatter([p2[0], q2[0]], [p2[1], q2[1]], color='green')
#     plt.pause(1)  # Pause for 1 second

# def draw_intersection_result(intersect):
#     if intersect:
#         plt.title('Line Segments Intersect (Area Test Method)')
#     else:
#         plt.title('Line Segments Do Not Intersect (Area Test Method)')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.legend()
#     plt.show()

# def main():
#     p1 = (1, 1)
#     q1 = (4, 4)
#     p2 = (5, 5)
#     q2 = (6, 6)

#     plt.scatter(*zip(p1, q1, p2, q2), color='red', marker='o', label='Endpoints')

#     draw_line_segment(p1, q1, p2, q2, 'Line Segment 1', 'Line Segment 2')

#     intersect = do_intersect(p1, q1, p2, q2)
#     draw_intersection_result(intersect)

# if __name__ == "__main__":
#     main()

#-----------------------------------------------------

#Line intersection algorithm using parametric approach(GUI BASED)

#Parametric approach best
# import tkinter as tk
# import matplotlib.pyplot as plt
# import numpy as np
# import time

# def parametric_intersection(p1, q1, p2, q2):
#     def parametric_equation(point1, point2, t):
#         return (1 - t) * point1[0] + t * point2[0], (1 - t) * point1[1] + t * point2[1]

#     for t in np.arange(0, 1.1, 0.1):
#         for s in np.arange(0, 1.1, 0.1):
#             x1, y1 = parametric_equation(p1, q1, t)
#             x2, y2 = parametric_equation(p2, q2, s)

#             plt.scatter([x1, x2], [y1, y2], color='blue', marker='o')
#             plt.plot([p1[0], q1[0]], [p1[1], q1[1]], color='blue', linestyle='--')
#             plt.plot([p2[0], q2[0]], [p2[1], q2[1]], color='green', linestyle='--')
#             plt.pause(0.5)
#             plt.clf()

#             if x1 == x2 and y1 == y2:
#                 return True

#     return False

# def draw_line_segment(p1, q1, p2, q2, label1, label2):
#     plt.plot([p1[0], q1[0]], [p1[1], q1[1]],
#              color='blue', label=label1)
#     plt.scatter([p1[0], q1[0]], [p1[1], q1[1]], color='blue')
#     plt.plot([p2[0], q2[0]], [p2[1], q2[1]],
#              color='green', label=label2)
#     plt.scatter([p2[0], q2[0]], [p2[1], q2[1]], color='green')

# def draw_intersection_result(intersect):
#     if intersect:
#         plt.title('Line Segments Intersect (Parametric Approach)')
#     else:
#         plt.title('Line Segments Do Not Intersect (Parametric Approach)')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.legend()
#     plt.show()

# def main():
#     p1 = (1, 1)
#     q1 = (4, 4)
#     p2 = (1, 4)
#     q2 = (4, 1)

#     plt.scatter(*zip(p1, q1, p2, q2), color='red', marker='o', label='Endpoints')

#     draw_line_segment(p1, q1, p2, q2, 'Line Segment 1', 'Line Segment 2')

#     intersect = parametric_intersection(p1, q1, p2, q2)
#     draw_intersection_result(intersect)

# if __name__ == "__main__":
#     main()

#--------------------------------------------------------
# Jarvis march Algorithm Step by Step
# import tkinter as tk
# import matplotlib.pyplot as plt

# def orientation(p, q, r):
#   val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#   if val == 0:
#     return 0
#   return 1 if val > 0 else 2

# def jarvis_march(points):
#   n = len(points)
#   if n < 3:
#     return "Convex hull not possible"

#   hull = []

#   l = min(range(n), key=lambda x: points[x][0])

#   p = l
#   q = 0

#   while True:
#     hull.append(p)
#     q = (p + 1) % n

#     for i in range(n):
#       if orientation(points[p], points[i], points[q]) == 2:
#         q = i

#     p = q

#     if p == l:
#       break

#     # Visualization - plot current state
#     draw_convex_hull(points, hull)

#   return hull

# def draw_convex_hull(points, hull_points):
#   plt.clf()
#   x = [point[0] for point in points]
#   y = [point[1] for point in points]

#   plt.scatter(x, y, color='blue', marker='o', label='Points')

#   hull_x = [points[i][0] for i in hull_points]
#   hull_y = [points[i][1] for i in hull_points]
#   hull_x.append(points[hull_points[0]][0])
#   hull_y.append(points[hull_points[0]][1])

#   plt.plot(hull_x,
#            hull_y,
#            color='red',
#            linestyle='-',
#            linewidth=2,
#            label='Convex Hull')

#   plt.xlabel('X-axis')
#   plt.ylabel('Y-axis')
#   plt.title('Jarvis March Convex Hull Algorithm')
#   plt.legend()
#   plt.pause(0.5)  # Add a pause for visualization
#   plt.draw()

# def main():
#   root = tk.Tk()
#   root.title("Jarvis March Convex Hull")

#   points = []

#   def add_point():
#     x_val = int(entry_x.get())
#     y_val = int(entry_y.get())
#     points.append((x_val, y_val))
#     canvas.create_oval(x_val - 3, y_val - 3, x_val + 3, y_val + 3, fill='blue')
#     entry_x.delete(0, 'end')
#     entry_y.delete(0, 'end')

#   def run_algorithm():
#     hull_points = jarvis_march(points)
#     draw_convex_hull(points, hull_points)

#   def load_from_file():
#     filename = entry_filename.get()
#     try:
#       with open(filename, 'r') as file:
#         lines = file.readlines()
#         points.extend(
#             [tuple(map(int,
#                        line.strip().split(','))) for line in lines])
#         for point in points:
#           x, y = point
#           canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='blue')
#     except FileNotFoundError:
#       pass

#   canvas = tk.Canvas(root, width=400, height=400)
#   canvas.pack()

#   label_filename = tk.Label(root, text="File Name:")
#   label_filename.pack()

#   entry_filename = tk.Entry(root)
#   entry_filename.pack()

#   button_load = tk.Button(root, text="Load from File", command=load_from_file)
#   button_load.pack()

#   label_x = tk.Label(root, text="X:")
#   label_x.pack()

#   entry_x = tk.Entry(root)
#   entry_x.pack()

#   label_y = tk.Label(root, text="Y:")
#   label_y.pack()

#   entry_y = tk.Entry(root)
#   entry_y.pack()

#   button_add = tk.Button(root, text="Add Point", command=add_point)
#   button_add.pack()

#   button_run = tk.Button(root, text="Run Algorithm", command=run_algorithm)
#   button_run.pack()

#   root.mainloop()

# if __name__ == "__main__":
#   plt.ion()  # Enable interactive mode for Matplotlib
#   main()

#-----------------------------------

#Graham scan step by step
# import tkinter as tk
# import matplotlib.pyplot as plt
# import numpy as np

# def orientation(p, q, r):
#     val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
#     if val == 0:
#         return 0
#     return 1 if val > 0 else 2

# def graham_scan(points):
#     n = len(points)
#     if n < 3:
#         return "Convex hull not possible"

#     pivot = min(range(n), key=lambda i: (points[i][1], points[i][0]))
#     sorted_points = sorted(range(n), key=lambda i: (np.arctan2(points[i][1] - points[pivot][1], points[i][0] - points[pivot][0]), points[i]))

#     hull = [sorted_points[0], sorted_points[1]]

#     def draw_current_state():
#         plt.clf()
#         x = [point[0] for point in points]
#         y = [point[1] for point in points]

#         plt.scatter(x, y, color='blue', marker='o', label='Points')

#         hull_x = [points[i][0] for i in hull]
#         hull_y = [points[i][1] for i in hull]
#         plt.plot(hull_x, hull_y, color='red', linestyle='-', linewidth=2, label='Current Convex Hull')

#         plt.xlabel('X-axis')
#         plt.ylabel('Y-axis')
#         plt.title('Graham Scan Convex Hull Algorithm')
#         plt.legend()
#         plt.pause(1)  # Adjust the pause as needed
#         plt.draw()

#     for i in range(2, n):
#         while len(hull) > 1 and orientation(points[hull[-2]], points[hull[-1]], points[sorted_points[i]]) != 2:
#             hull.pop()

#         hull.append(sorted_points[i])
#         draw_current_state()

#     return hull

# def draw_convex_hull(points, hull_points):
#     x = [point[0] for point in points]
#     y = [point[1] for point in points]

#     plt.scatter(x, y, color='blue', marker='o', label='Points')

#     hull_x = [points[i][0] for i in hull_points]
#     hull_y = [points[i][1] for i in hull_points]
#     hull_x.append(points[hull_points[0]][0])
#     hull_y.append(points[hull_points[0]][1])

#     plt.plot(hull_x, hull_y, color='red', linestyle='-', linewidth=2, label='Convex Hull')

#     plt.xlabel('X-axis')
#     plt.ylabel('Y-axis')
#     plt.title('Graham Scan Convex Hull Algorithm')
#     # plt.legend()
#     plt.show()

# def main():
#     # GUI for user input
#     root = tk.Tk()
#     root.title("Graham Scan Convex Hull")

#     points = []

#     def add_point():
#         x_val = int(entry_x.get())
#         y_val = int(entry_y.get())
#         points.append((x_val, y_val))
#         canvas.create_oval(x_val - 3, y_val - 3, x_val + 3, y_val + 3, fill='blue')
#         entry_x.delete(0, 'end')
#         entry_y.delete(0, 'end')

#     def run_algorithm():
#         hull_points = graham_scan(points)
#         draw_convex_hull(points, hull_points)

#     def load_from_file():
#         filename = entry_filename.get()
#         try:
#             with open(filename, 'r') as file:
#                 lines = file.readlines()
#                 points.extend([tuple(map(int, line.strip().split(','))) for line in lines])
#                 for point in points:
#                     x, y = point
#                     canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='blue')
#         except FileNotFoundError:
#             pass

#     canvas = tk.Canvas(root, width=400, height=400)
#     canvas.pack()

#     label_filename = tk.Label(root, text="File Name:")
#     label_filename.pack()

#     entry_filename = tk.Entry(root)
#     entry_filename.pack()

#     button_load = tk.Button(root, text="Load from File", command=load_from_file)
#     button_load.pack()

#     label_x = tk.Label(root, text="X:")
#     label_x.pack()

#     entry_x = tk.Entry(root)
#     entry_x.pack()

#     label_y = tk.Label(root, text="Y:")
#     label_y.pack()

#     entry_y = tk.Entry(root)
#     entry_y.pack()

#     button_add = tk.Button(root, text="Add Point", command=add_point)
#     button_add.pack()

#     button_run = tk.Button(root, text="Run Algorithm", command=run_algorithm)
#     button_run.pack()

#     root.mainloop()

# if __name__ == "__main__":
#     plt.ion()  # Enable interactive mode for Matplotlib
#     main()

#-----------------------------------------

#--------------------------------------------------------
#Quick Elimination

# import tkinter as tk
# from tkinter import filedialog
# import matplotlib.pyplot as plt
# import matplotlib.patches as patches
# import time
# import math

# class ConvexHullGUI:
#     def __init__(self, master):
#         self.master = master
#         self.master.title("Convex Hull Algorithm - Quick Elimination")
#         self.canvas = tk.Canvas(master, width=400, height=400, bg='white')
#         self.canvas.pack()

#         # Convex hull points
#         self.convex_hull = []

#         # Visualization speed
#         self.speed = 100

#         # Buttons
#         self.load_button = tk.Button(master, text="Load Points File", command=self.load_points)
#         self.load_button.pack()

#         self.start_button = tk.Button(master, text="Start Algorithm", command=self.start_algorithm, state=tk.DISABLED)
#         self.start_button.pack()

#     def load_points(self):
#         file_path = filedialog.askopenfilename(title="Select Points File", filetypes=[("Text files", "*.txt")])
#         if file_path:
#             with open(file_path, 'r') as file:
#                 points = [tuple(map(int, line.strip().split())) for line in file]
#                 self.points = points
#                 self.draw_points()
#                 self.start_button.config(state=tk.NORMAL)

#     def draw_points(self):
#         self.canvas.delete("all")  # Clear canvas
#         for point in self.points:
#             x, y = point
#             self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='black')

#     def draw_convex_hull(self):
#         self.canvas.delete("convex_hull")
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='red', width=2, tags="convex_hull")

#     def start_algorithm(self):
#         # Step 1: Find extremal points
#         self.find_extremal_points()

#         # Draw the quadrilateral formed by extremal points
#         self.draw_quadrilateral()

#         # Step 2: Sort the remaining points
#         self.points.sort()

#         # Step 3: Apply Quick Elimination algorithm
#         self.quick_elimination(0, len(self.points) - 1)

#         # Draw convex hull
#         self.draw_convex_hull()

#         # Draw final plot using Matplotlib
#         self.draw_final_plot()

#     def find_extremal_points(self):
#         x_min = min(self.points, key=lambda p: p[0])
#         x_max = max(self.points, key=lambda p: p[0])
#         y_min = min(self.points, key=lambda p: p[1])
#         y_max = max(self.points, key=lambda p: p[1])

#         self.convex_hull.extend([x_min, y_max, x_max, y_min])

#     def draw_quadrilateral(self):
#         # Draw quadrilateral formed by extremal points
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='gray', width=1)

#         # Close the quadrilateral
#         x1, y1 = self.convex_hull[-1]
#         x2, y2 = self.convex_hull[0]
#         self.canvas.create_line(x1, y1, x2, y2, fill='gray', width=1)

#     def quick_elimination(self, start, end):
#         for i in range(start, end + 1):
#             orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             while len(self.convex_hull) >= 2 and orientation < 0:
#                 self.convex_hull.pop()
#                 orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             self.convex_hull.append(self.points[i])
#             self.animate()
#             self.master.update()
#             self.master.after(self.speed)

#     def point_orientation(self, p, q, r):
#         return (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])

#     def animate(self):
#         self.canvas.delete("animation")
#         for point in self.convex_hull:
#             x, y = point
#             self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='blue', tags="animation")
#             time.sleep(0.1)

#     def draw_final_plot(self):
#         x, y = zip(*self.convex_hull)
#         plt.figure()
#         plt.plot(x, y, 'ro-')
#         plt.title('Convex Hull')
#         plt.xlabel('X-axis')
#         plt.ylabel('Y-axis')
#         plt.grid(True)
#         plt.show()

# root = tk.Tk()
# app = ConvexHullGUI(root)
# root.mainloop()

# import tkinter as tk
# from tkinter import filedialog
# import matplotlib.pyplot as plt
# import time

# class ConvexHullGUI:
#     def __init__(self, master):
#         self.master = master
#         self.master.title("Convex Hull Algorithm - Quick Elimination")
#         self.canvas = tk.Canvas(master, width=400, height=400, bg='white')
#         self.canvas.pack()

#         # Convex hull points
#         self.convex_hull = []

#         # Visualization speed
#         self.speed = 100

#         # Buttons
#         self.load_button = tk.Button(master, text="Load Points File", command=self.load_points)
#         self.load_button.pack()

#         self.start_button = tk.Button(master, text="Start Algorithm", command=self.start_algorithm, state=tk.DISABLED)
#         self.start_button.pack()

#     def load_points(self):
#         file_path = filedialog.askopenfilename(title="Select Points File", filetypes=[("Text files", "*.txt")])
#         if file_path:
#             with open(file_path, 'r') as file:
#                 points = [tuple(map(int, line.strip().split())) for line in file]
#                 self.points = points
#                 self.draw_points()
#                 self.start_button.config(state=tk.NORMAL)

#     def draw_points(self):
#         self.canvas.delete("all")  # Clear canvas
#         for point in self.points:
#             x, y = point
#             self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='black')

#     def draw_convex_hull(self):
#         self.canvas.delete("convex_hull")
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='red', width=2, tags="convex_hull")

#     def draw_quadrilateral(self):
#         # Draw quadrilateral formed by extremal points
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='gray', width=3)

#         # Close the quadrilateral
#         x1, y1 = self.convex_hull[-1]
#         x2, y2 = self.convex_hull[0]
#         self.canvas.create_line(x1, y1, x2, y2, fill='gray', width=3)

#     def start_algorithm(self):
#         # Step 1: Find extremal points
#         self.find_extremal_points()

#         # Draw the quadrilateral formed by extremal points
#         self.draw_quadrilateral()
#         self.master.update()
#         time.sleep(1)

#         # Step 2: Sort the remaining points
#         self.points.sort()

#         # Step 3: Apply Quick Elimination algorithm
#         self.quick_elimination(0, len(self.points) - 1)

#         # Draw final plot using Matplotlib
#         self.draw_final_plot()

#     def find_extremal_points(self):
#         x_min = min(self.points, key=lambda p: p[0])
#         x_max = max(self.points, key=lambda p: p[0])
#         y_min = min(self.points, key=lambda p: p[1])
#         y_max = max(self.points, key=lambda p: p[1])

#         self.convex_hull.extend([x_min, y_max, x_max, y_min])

#     def quick_elimination(self, start, end):
#         for i in range(start, end + 1):
#             orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             while len(self.convex_hull) >= 2 and orientation < 0:
#                 self.convex_hull.pop()
#                 orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             self.convex_hull.append(self.points[i])
#             self.animate()
#             self.master.update()
#             self.master.after(self.speed)

#         # Draw the final convex hull
#         self.draw_convex_hull()

#     def animate(self):
#         self.canvas.delete("animation")
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='blue', width=2, tags="animation")
#             time.sleep(0.1)

#     def point_orientation(self, p, q, r):
#         return (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])

#     def draw_final_plot(self):
#         x, y = zip(*self.convex_hull)
#         plt.figure()
#         plt.plot(x, y, 'ro-')
#         plt.title('Convex Hull')
#         plt.xlabel('X-axis')
#         plt.ylabel('Y-axis')
#         plt.grid(True)
#         plt.show()

# root = tk.Tk()
# app = ConvexHullGUI(root)
# root.mainloop()

#Quick Elimination
# import tkinter as tk
# from tkinter import filedialog
# import matplotlib.pyplot as plt
# import time

# class ConvexHullGUI:
#     def __init__(self, master):
#         self.master = master
#         self.master.title("Convex Hull Algorithm - Quick Elimination")
#         self.canvas = tk.Canvas(master, width=400, height=400, bg='white')
#         self.canvas.pack()

#         # Convex hull points
#         self.convex_hull = []

#         # Visualization speed
#         self.speed = 100

#         # Buttons
#         self.load_button = tk.Button(master, text="Load Points File", command=self.load_points)
#         self.load_button.pack()

#         self.start_button = tk.Button(master, text="Start Algorithm", command=self.start_algorithm, state=tk.DISABLED)
#         self.start_button.pack()

#     def load_points(self):
#         file_path = filedialog.askopenfilename(title="Select Points File", filetypes=[("Text files", "*.txt")])
#         if file_path:
#             with open(file_path, 'r') as file:
#                 points = [tuple(map(int, line.strip().split())) for line in file]
#                 self.points = points
#                 self.draw_points()
#                 self.start_button.config(state=tk.NORMAL)

#     def draw_points(self):
#         self.canvas.delete("all")  # Clear canvas
#         for point in self.points:
#             x, y = point
#             self.canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill='black')

#     def draw_convex_hull(self):
#         self.canvas.delete("convex_hull")
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='red', width=2, tags="convex_hull")

#     def start_algorithm(self):
#         # Step 1: Find extremal points
#         self.find_extremal_points()

#         # Draw the extremal points
#         self.draw_points()
#         self.master.update()
#         time.sleep(1)

#         # Step 2: Sort the remaining points
#         self.points.sort()

#         # Step 3: Apply Quick Elimination algorithm
#         self.quick_elimination(0, len(self.points) - 1)

#         # Draw final plot using Matplotlib
#         self.draw_final_plot()

#     def find_extremal_points(self):
#         x_min = min(self.points, key=lambda p: p[0])
#         x_max = max(self.points, key=lambda p: p[0])
#         y_min = min(self.points, key=lambda p: p[1])
#         y_max = max(self.points, key=lambda p: p[1])

#         self.convex_hull.extend([x_min, y_max, x_max, y_min])

#     def quick_elimination(self, start, end):
#         for i in range(start, end + 1):
#             orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             while len(self.convex_hull) >= 2 and orientation < 0:
#                 self.convex_hull.pop()
#                 orientation = self.point_orientation(self.convex_hull[-2], self.convex_hull[-1], self.points[i])

#             self.convex_hull.append(self.points[i])
#             self.animate()
#             self.master.update()
#             self.master.after(self.speed)

#         # Draw the final convex hull
#         self.draw_convex_hull()

#     def animate(self):
#         self.canvas.delete("animation")
#         for i in range(len(self.convex_hull) - 1):
#             x1, y1 = self.convex_hull[i]
#             x2, y2 = self.convex_hull[i + 1]
#             self.canvas.create_line(x1, y1, x2, y2, fill='blue', width=2, tags="animation")
#             time.sleep(0.1)

#     def point_orientation(self, p, q, r):
#         return (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])

#     def draw_final_plot(self):
#         x, y = zip(*self.convex_hull)
#         plt.clf()  # Clear the existing plot
#         plt.plot(x, y, 'ro-')
#         plt.title('Convex Hull')
#         plt.xlabel('X-axis')
#         plt.ylabel('Y-axis')
#         plt.grid(True)
#         plt.show()

# root = tk.Tk()
# app = ConvexHullGUI(root)
# root.mainloop()













