import logging

#logger
logger=logging.getLogger(__name__)
logger.setLevel(logging.INFO)

#filehandler
filehandler = logging.FileHandler('employee.log')
filehandler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
logger.addHandler(filehandler)


#logging.basicConfig(filename='employee.log', level=logging.INFO,format='%(levelname)s:%(name)s:%(message)s')

class Employee:
    """A sample Employee class"""

    def __init__(self, first, last):
        self.first = first
        self.last = last

        logger.info(f"Created Employee: {self.fullname} - {self.email}")

    @property#to access methods like attributes
    def email(self):
        return '{}.{}@email.com'.format(self.first, self.last)

    @property
    def fullname(self):
        return '{} {}'.format(self.first, self.last)


emp_1 = Employee('John', 'Smith')
emp_2 = Employee('Corey', 'Schafer')
emp_3 = Employee('Jane', 'Doe')
