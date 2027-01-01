<a className="gh-badge" href="https://datahub.io/core/s-and-p-500"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Monthly S&P 500 historical data since 1871, as a CSV to download: price, dividends, earnings, inflation and P/E ratio. The S&P 500 (Standard and Poor's 500) is an index of about 500 large companies listed in the US, weighted by the value of the shares the public can trade. A committee at S&P Dow Jones Indices picks them, so they are not simply the 500 largest. After the 1929 crash, prices took 29 years to get back to where they had been, after inflation. Looking for the companies? See the [S&P 500 companies list](https://datahub.io/core/s-and-p-500-companies).

## What stands out

- **US shares cost 41 times their average inflation-adjusted earnings of the past ten years in August 2026**, the most since the dot-com bubble of 1999 and 2000. In December it was 38. The average since 1881 is about 18.
- **That measure peaked at 44 in December 1999** and was lowest in December 1920, at under 5.
- **Recovering from a crash can take decades.** After inflation, and leaving out dividends, the index took until November 1958 to pass its level of September 1929, and until November 2014 to pass that of August 2000.
- **From September 1929 to June 1932 it lost 81% after inflation.**

The index as we know it, with 500 companies, dates from 1957; Shiller joined earlier series to it. Figures are monthly averages, except the latest month, which is a single day. They are as of December 2026.

## Stories from this data

- [The S&P 500 since 1871, with and without inflation](https://datahub.io/blog/150-years-of-the-s-p-500-what-the-data-really-shows): The S&P 500 has gone from under 5 points in 1871 to more than 7,000. Take out inflation and the climb is far smaller: after the late 1960s, prices took more than two decades to get ahead for good.

## Data

The data provided here is a tidied and CSV'd version of that collected and
prepared by the Economist Robert Shiller and made [available on his
website][shiller], which he keeps updating. A GitHub Action downloads his
latest workbook on the 1st of each month.

Blank cells mean "not known": Shiller publishes dividends and earnings with a
lag, so for the latest months `Dividend`, `Earnings`, `Real Dividend`,
`Real Earnings` and, where it depends on them, `PE10` are blank until he fills
them in. `PE10` (the Shiller CAPE ratio) is also blank for 1871-01 through
1880-12, because it needs 10 years of trailing real earnings.

`Real Price`, `Real Dividend` and `Real Earnings` are in dollars of the latest
month in the file: Shiller rebases them at every update, so the whole real
series shifts slightly each month. The latest month is provisional: its price
and long interest rate are a single day's value (for example "Nov price is Nov
12th close") and its CPI is estimated, and Shiller replaces them with the
monthly figures at the next update.

Earlier versions of this dataset extended the series after 2023 with price-only
rows from FRED. Shiller's data now covers recent months, so that extension has
been removed.

[shiller]: https://shillerdata.com/

### Source Data Construction

Details of the data construction as described on Shiller's website (and
slightly reformatted):

> Stock market data used in my book, Irrational Exuberance [Princeton University Press 2000, Broadway Books 2001, 2nd ed., 2005] are available for download, Excel file (xls). This data set consists of monthly stock price, dividends, and earnings data and the consumer price index (to allow conversion to real values), all starting January 1871.
> 
> The price, dividend, and earnings series are from the same sources as described in Chapter 26 of my earlier book (Market Volatility [Cambridge, MA: MIT Press, 1989]), although now I use monthly data, rather than annual data. Monthly dividend and earnings data are computed from the S&P four-quarter totals for the quarter since 1926, with linear interpolation to monthly figures. Dividend and earnings data before 1926 are from Cowles and associates (Common Stock Indexes, 2nd ed. [Bloomington, Ind.: Principia Press, 1939]), interpolated from annual data.
>
> Stock price data are monthly averages of daily closing prices through January 2000, the last month available as this book goes to press. The CPI-U (Consumer Price Index-All Urban Consumers) published by the U.S. Bureau of Labor Statistics begins in 1913; for years before 1913 1 spliced to the CPI Warren and Pearson's price index, by multiplying it by the ratio of the indexes in January 1913. December 1999 and January 2000 values for the CPI-U are extrapolated. See George F. Warren and Frank A. Pearson, Gold and Prices (New York: John Wiley and Sons, 1935). Data are from their Table 1, pp. 11–14.
>
> For the Plots, I have multiplied the inflation-corrected series by a constant so that their value in january 2000 equals their nominal value, i.e., so that all prices are effectively in January 2000 dollars.

That passage describes the original book edition. In the current workbook, and in this dataset, real values are in dollars of the latest month (see above).


## License

No exact statement on license of original data but given size and factual
nature believe one can assume these are public domain (and I, the maintainer,
explicitly license under the ODC Public Domain Dedication and License (PDDL)).

That said, it would be natural to credit Robert Shiller for preparing this
dataset and kindly making it publicly available.

## Trademark

S&P 500® is a trademark of S&P Dow Jones Indices LLC. DataHub is not affiliated with, sponsored by or endorsed by S&P Dow Jones Indices LLC.
