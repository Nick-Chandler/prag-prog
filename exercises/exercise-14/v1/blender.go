package main

import (
	"fmt"
	"errors"
	"strconv"
	"math"
)

type blender struct{
	speed int
	full bool
}

func (b blender) getSpeed() int {
	return b.speed
}
func (b *blender) setSpeed(x int) (error){
	if x < 0 || x >=10 {
		return errors.New("given speed of " + strconv.Itoa(x) + " is invalid")
	}
	var currentSpeed int = b.getSpeed()

	if math.Abs(float64(x-currentSpeed)) != 1{
		return errors.New("can only change speed by one at a time")
	}

	if !b.isFull(){
		return errors.New("cannot change speed when empty")
	}
	
	b.speed = x
	fmt.Println("changed speed to",strconv.Itoa(x))

	return nil
}

func (b blender) isFull() bool {
	return b.full
}

func (b *blender) fill() error {
	if b.getSpeed() > 0 {
		return errors.New("cannot fill blender while running")
	}
	b.full = true
	fmt.Println("blender filled")
	return nil
}

func (b *blender) empty() error {
	if b.getSpeed() > 0 {
		return errors.New("cannot empty blender while running")
	} 
	b.full = false
	fmt.Println("blender emptied")
	return nil
}


