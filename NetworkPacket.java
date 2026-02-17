import java.util.Scanner;

public class NetworkPacket{
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.println("Unsigned 32-bit Network Simulation");
        
        System.out.print("Enter a large Packet Sequence Number: ");
        String rawInput = input.nextLine();

        int unsignedSequence = Integer.parseUnsignedInt(rawInput);

        System.out.println("\nPacket Header Processed");
        System.out.println("Binary Representation: " + Integer.toBinaryString(unsignedSequence));
        System.out.println("Interpreted as Signed: " + unsignedSequence);
        System.out.println("Interpreted as Unsigned: " + Integer.toUnsignedString(unsignedSequence));

        System.out.println("\nSimulating next packet (Sequence + 100)...");
        int nextPacket = unsignedSequence + 100;
        System.out.println("Next Packet ID: " + Integer.toUnsignedString(nextPacket));
    }
}