package main

import "fmt"

// wrapper for testing speed changes
// includes error handling
func speedChange(b *blender, x int){
	err := b.setSpeed(x)

	if err != nil{
		fmt.Println("Could not change speed - ",err)
	}
}

func main(){

	// init blender
	var b blender = blender{}
	b.fill()

}