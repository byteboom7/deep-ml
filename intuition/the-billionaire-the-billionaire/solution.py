def typical_person(salaries):
    sort_sal = sorted(salaries)
    if len(sort_sal) % 2 == 0:
        salary_one = len(sort_sal) // 2
        salary_two = (len(sort_sal) // 2) - 1
        return (sort_sal[salary_one] + sort_sal[salary_two])/2
    
    return(sort_sal[len(sort_sal)//2])
