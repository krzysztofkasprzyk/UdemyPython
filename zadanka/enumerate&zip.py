projects = ['Brexit', 'Nord Stream', 'US Mexico Border']
leaders = ['Theresa May', 'Wladimir Putin', 'Donald Trump and Bill Clinton']

for index,(proj,lead) in enumerate(zip(projects, leaders)):
    print(" {} -> The leader of {} is {}".format(index+1,proj, lead))


dates = ['2016-06-23', '2016-08-29', '1994-01-01']

for index,(proj,dat,lead) in enumerate(zip(projects, dates,leaders)):
    print(" {} -> The leader of {} started {} is {}".format(index+1,proj, dat,lead))

instructions = {}

instructions['birst name'] = 'john'
instructions['aast name'] = 'walker'
instructions['street'] = 'Health and Strength street'
instructions['city'] = 'Moscow'

print(instructions.keys())