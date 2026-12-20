import pytest
import userStat

from main import display_statistics

#First test is to check the user health
#class is called from userstat and will display the display_statistics
def test_health(capsys):
    #will call the display statistic function and show the stat for health
    display_statistics(100, 80, 20, 50, 45)
    #capture the output of the function
    output = capsys.readouterr().out
    #the resulting output should show the health
    assert "Health: 100" in output

#second test is to check the oxygen of the user
#call the display stat class
def test_oxygen(capsys):
    #should display the oxygen amount
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Oxygen: 80" in output

def test_oxygen(capsys):
    #should display the oxygen amount
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Oxygen: 70" in output

def test_oxygen(capsys):
    #should display the oxygen amount
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Oxygen: 45" in output

def test_oxygen(capsys):
    #should display the oxygen amount
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Oxygen: 8" in output

def test_power(capsys):
    #should display the power of the user
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Power: 20" in output

def test_power(capsys):
    #should display the power of the user
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Power: 40" in output

def test_power(capsys):
    #should display the power of the user
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Power: 50" in output

def test_power(capsys):
    #should display the power of the user
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Power: 100" in output

def test_survivalPoints(capsys):
    #should display the survival point of the user
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Survival Points: 50" in output

def test_timeRemaining(capsys):
    #should show the amount of time left
    display_statistics(100, 80, 20, 50, 45)
    output = capsys.readouterr().out
    assert "Time Remaining: 45"

