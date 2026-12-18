import tkinter
import sqlite3

class databaseConnection:
    def __init__(self):
        self.main_window = tkinter.Tk()

        self.create_table_frame()
        self.create_sort_frame()
        self.create_label_frame()
        self.create_insert_frame()

        tkinter.mainloop()

    def create_table_frame(self):
        self.table_frame = tkinter.Frame(self.main_window)

        self.city_listbox = tkinter.Listbox(
            self.table_frame, selectmode=tkinter.SINGLE, height=10, width = 40)

        self.city_listbox.pack(side='left', padx=5, pady=5)

        self.scrollbar = tkinter.Scrollbar(self.table_frame,
                                           orient=tkinter.VERTICAL)
        self.scrollbar.config(command=self.city_listbox.yview)
        self.city_listbox.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side='right', fill=tkinter.Y)

        self.population_asc()

        self.table_frame.pack()

    def create_sort_frame(self):
        self.sort_frame = tkinter.Frame(self.main_window)

        self.population_asc_button = tkinter.Button(self.sort_frame,
                                                    text='Display Population Ascending',
                                                    command=self.population_asc)
        self.population_desc_button = tkinter.Button(self.sort_frame,
                                                     text='Display Population Descending',
                                                     command=self.population_desc)
        self.city_name_desc_button = tkinter.Button(self.sort_frame,
                                                    text='Display City Name Descending',
                                                    command=self.city_name_desc)
        self.population_total_button = tkinter.Button(self.sort_frame,
                                                      text='Display Total Population',
                                                      command=self.population_total)

        self.population_asc_button.pack(side='left')
        self.population_desc_button.pack(side='left')
        self.city_name_desc_button.pack(side='left')
        self.population_total_button.pack(side='left')

        self.sort_frame.pack()

    def create_label_frame(self):
        self.label_frame = tkinter.Frame(self.main_window)

        self.total_population_label = tkinter.Label(self.label_frame,
                                                    text='Total Population: 0')
        self.total_population_label.pack(side='left')

        self.label_frame.pack()

    def create_insert_frame(self):
        self.insert_frame = tkinter.Frame(self.main_window)

        self.city_name_entry = tkinter.Entry(self.insert_frame, width=18)
        self.population_entry = tkinter.Entry(self.insert_frame, width=18)
        self.add_city_button = tkinter.Button(self.insert_frame, text='Add City', command=self.add_city)

        self.city_name_entry.pack(side='left')
        self.population_entry.pack(side='left')
        self.add_city_button.pack(side='left')

        self.insert_frame.pack()

    def population_asc(self):
        conn = sqlite3.connect('cities.db')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM Cities ORDER BY Population ASC''')
        results = cur.fetchall()
        conn.close()

        self.city_listbox.delete(0, tkinter.END)
        for city in results:
            self.city_listbox.insert(tkinter.END, f'{city[0]:<3}{city[1]:20}{city[2]:,.0f}')

    def population_desc(self):
        conn = sqlite3.connect('cities.db')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM Cities ORDER BY Population DESC''')
        results = cur.fetchall()
        conn.close()

        self.city_listbox.delete(0, tkinter.END)
        for city in results:
            self.city_listbox.insert(tkinter.END, f'{city[0]:<3}{city[1]:20}{city[2]:,.0f}')

    def city_name_desc(self):
        conn = sqlite3.connect('cities.db')
        cur = conn.cursor()
        cur.execute('''SELECT * FROM Cities ORDER BY CityName DESC''')
        results = cur.fetchall()
        conn.close()

        self.city_listbox.delete(0, tkinter.END)
        for city in results:
            self.city_listbox.insert(tkinter.END, f'{city[0]:<3}{city[1]:<20}{city[2]:,.0f}')

    def population_total(self):
        conn = sqlite3.connect('cities.db')
        cur = conn.cursor()
        cur.execute('''SELECT SUM(Population) FROM Cities''')
        total_population = cur.fetchone()[0]
        conn.close()

        self.total_population_label.config(text=f"Total Population: {total_population}")

    def add_city(self):
        city_name = self.city_name_entry.get()
        population = self.population_entry.get()

        if city_name and population:
            conn = sqlite3.connect('cities.db')
            cur = conn.cursor()
            cur.execute('''INSERT INTO Cities (CityName, Population) VALUES (?, ?)''',
                        (city_name, population))
            conn.commit()
            conn.close()

            self.city_name_entry.delete(0, tkinter.END)
            self.population_entry.delete(0, tkinter.END)

            self.city_name_desc()

def main():
    gui = databaseConnection()

if __name__ == '__main__':
    main()
