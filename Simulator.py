import numpy as np
import matplotlib.pyplot as plt

pop = 12_000_000
employmentrate = 0.6620
t80= [5_000, 10_000]
t20= [920, 1200]
mt100= [10_000, 20_000]
def pop20(pop, employmentrate,t20):
    xs = np.random.randint(t20[0], t20[1], size=int(0.2*(pop*employmentrate)))
    return xs
def pop80(pop, employmentrate,t80):
    xs = np.random.randint(t80[0], t80[1], size=int(0.8*(pop*employmentrate)))
    return xs
def pop100(pop, employmentrate,mt100):
    xs = np.random.randint(mt100[0], mt100[1], size=int(1*(pop*employmentrate)))
    return xs
xs = pop20(pop, employmentrate, t20)
xss = pop80(pop, employmentrate, t80)
xs100 = pop100(pop, employmentrate, mt100)
p20=xs.sum()
p80=xss.sum()
pmt100=xs100.sum()
print(f"{int(p20):,}")
print(f"{int(pmt100):,}")
print(f"{int(p80):,}")
print(f"{int(p20+p80+pmt100):,}")
plot_data = [p20, p80, pmt100]
labels = ['20% of population', '80% of population', '100% of population']
plt.bar(labels, plot_data)
plt.title('Population Income Distribution')
plt.ylabel('Total Income')
plt.show()





# Be aware, this cannot simulate real economies due to the lack of data and the complexity of real-world economic systems, and correct limits for the percentile individual revenue3. This is a simplified model for illustrative purposes only.