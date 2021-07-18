package application;


import java.util.concurrent.TimeUnit;
import java.io.*;
import java.net.DatagramPacket;
import java.net.DatagramSocket;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.net.SocketException;
import java.net.UnknownHostException;  
import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;
import com.kuka.roboticsAPI.deviceModel.LBR;

import javax.inject.Inject;
import com.kuka.roboticsAPI.applicationModel.RoboticsAPIApplication;
import static com.kuka.roboticsAPI.motionModel.BasicMotions.*;

import com.kuka.roboticsAPI.deviceModel.LBR;
import com.kuka.roboticsAPI.geometricModel.Frame;
import com.kuka.roboticsAPI.sensorModel.DataRecorder;
import com.kuka.roboticsAPI.sensorModel.DataRecorder.AngleUnit;
import com.kuka.roboticsAPI.uiModel.ApplicationDialogType;


public class Arm_angle_test extends RoboticsAPIApplication {
    @Inject
    private LBR iiwa7; //arm angle
    //Socket Program
    private DatagramSocket socket;
	private int port = 30000; 
	private String IP_laptop = "10.1.1.168";
	
	public void sendMessage(String msg, InetAddress address, int port){
			try {  
				byte[] bufferO = new byte[1024];
				bufferO = msg.getBytes();    
				DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length,address, port);
				DatagramSocket socket = new DatagramSocket(); 
				socket.send(packet); 
				System.out.println(socket.isConnected());
				socket.close();
				System.out.println(socket.isConnected());
			} catch (UnknownHostException e) { e.printStackTrace(); } 
			  catch (IOException e) 		 { e.printStackTrace();  }  
	}
	public void sendMessage(String msg){
		try {  
			byte[] bufferO = new byte[1024];
			bufferO = msg.getBytes();    
			DatagramPacket packet = new DatagramPacket(bufferO, bufferO.length, InetAddress.getByName(IP_laptop), port);
			socket.send(packet); 
		} catch (UnknownHostException e) { e.printStackTrace(); } 
		  catch (IOException e) 		 { e.printStackTrace();  }  
}
	

    private final static String informationText=
            "Press 'OK' to proceed!"+ "\n" +
                    "\n" +
                    "The robot moves as per the given program " +
                    "given path will be executed." + "\n" +
                    "In a next step the robot will move in nullspace by ? in both directions.";



        @Override
        public void initialize() {
            // initialize your application here
            // Socket program
            		try {
			socket = new DatagramSocket(port);
		} catch (IOException e) {
			e.printStackTrace();
			System.exit(1);
		}
            //Arm angle 
            iiwa7 = getContext().getDeviceFromType(LBR.class);
        }

        @Override
        public void dispose() {
        if (socket.isConnected()){
			socket.close();
		}
        }

        @Override
        public void run() {
            
            // Log or recording
                    
            

            //arm angle
            
            
            double override = 0.3;
            getApplicationControl().setApplicationOverride(override);
            iiwa7.move(ptpHome());
            
            
            System.out.println("Point 1  \n");
            iiwa7.move(ptp(0,0.7853981634,0,-1.570796327,0,-0.7853981634,0));
            Frame P1 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 2  \n");
            iiwa7.move(ptp(0.4874704601,0.9278170304,0,-1.285609527,0.7241371067,-0.7853981634,-0.5585053606));
            Frame P2 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());
            

            iiwa7.move(ptpHome());
            System.out.println("Point 3  \n");
            iiwa7.move(ptp(-0.3998549316,0.8751080869,0.5829399702,-1.570796327,0,-0.7853981634,-0.436332313));
            Frame P3 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
         System.out.println("Point 4  \n");
            iiwa7.move(ptp(0.1809906434,0.99640847,0.5274385,-1.285609527,0.5527457741,-0.9416051315,-0.8339183166));
            Frame P4 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 5  \n");
            iiwa7.move(ptp(-0.6536258049,1.098859297,1.035154779,-1.570796327,0,-0.7853981634,-0.872664626));
            Frame P5 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 6  \n");
            iiwa7.move(ptp(-0.03316125579,1.175130185,0.9793042433,-1.285609527,0.3530801077,-1.056447796,-1.112123799));
            Frame P6 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 7  \n");
            iiwa7.move(ptp(-0.7679448709,1.386664091,1.383522498,-1.570796327,0,-0.7853981634,-1.308996939));
            Frame P7 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 8  \n");
            iiwa7.move(ptp(-0.1385791426,1.414938425,1.359436954,-1.285609527,0.1350884841,-1.119803248,-1.397485132));
            Frame P8 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 9  \n");
            iiwa7.move(ptp(-0.7853981634,1.570796327,1.570796327,-1.570796327,0,-0.7853981634,-1.570796327));
            Frame P9 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 10  \n");
            iiwa7.move(ptp(-0.1551597705,1.570796327,1.570796327,-1.285609527,0,-1.130449757,-1.570796327));
            Frame P10 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 11  \n");
            iiwa7.move(ptp(0,0.7853981634,0,-1.570796327,0,-0.7853981634,0));
            Frame P11 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 12  \n");
            iiwa7.move(ptp(0.4874704601,0.9278170304,0,-1.285609527,0.7241371067,-0.7853981634,-0.5585053606));
            Frame P12 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 13  \n");
            iiwa7.move(ptp(0.3998549316,0.8751080869,-0.5829399702,-1.570796327,0,-0.7853981634,0.436332313));
            Frame P13 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 14  \n");
            iiwa7.move(ptp(0.7941248097,0.99640847,-0.5274385,-1.285609527,0.8524188067,-0.5991715322,-0.2712241658));
            Frame P14 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 15  \n");
            iiwa7.move(ptp(0.6536258049,1.098859297,-1.035154779,-1.570796327,0,-0.7853981634,0.872664626));
            Frame P15 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 16  \n");
            iiwa7.move(ptp(0.7679448709,1.386664091,-1.383522498,-1.570796327,0,-0.7853981634,1.308996939));
            Frame P16 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 17  \n");
            iiwa7.move(ptp(1.113869129,1.414938425,-1.359436954,-1.285609527,0.6269222673,-0.2080432468,0.7216936457));
            Frame P17 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());

            iiwa7.move(ptpHome());
            System.out.println("Point 18  \n");
            iiwa7.move(ptp(0.7853981634,1.570796327,-1.570796327,-1.570796327,0,-0.7853981634,1.570796327));
            Frame P18 = iiwa7.getCurrentCartesianPosition(iiwa7.getFlange());          

			
            
          
          //Logger Function
            //getLogger().info("Show modal dialog and wait for user to confirm");
            //int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
            //if (isCancel == 1)
            //{
            //    return;
            //}
           
            // socket program
               
		System.out.println("Start"); 
		System.out.println("udpClient" ); 
		String message = "b";
		
		try {
			socket.setReuseAddress(true);
		} catch (SocketException e) {e.printStackTrace();}
		
		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );

		sendMessage(message);
		System.out.println("sent: " + message + " from port: " + socket.getLocalPort() );
		
		socket.close();
		System.out.println(socket.isConnected());
		
		getLogger().info("Show modal dialog and wait for user to confirm");
        int isCancel = getApplicationUI().displayModalDialog(ApplicationDialogType.QUESTION, informationText, "OK", "Cancel");
        if (isCancel == 1)
        {
            return;
        }
        
       
        
        
        DataRecorder rec = new DataRecorder("Recording_Arm_Angle_Test_10.log",600,TimeUnit.SECONDS,10);


        rec.addCurrentJointPosition(iiwa7, AngleUnit.Degree);
        //rec.addCurrentCartesianPositionXYZ(current);
        

		rec.enable();
         
         rec.startRecording();

         iiwa7.move(ptpHome());
            iiwa7.move(ptp(P1));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P2));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(ptp(P3));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
           
            iiwa7.move(lin(P4));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P5));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P6));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P7));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P8));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P9));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P10));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P11));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P12));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P13));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P14));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P15));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P16));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

            iiwa7.move(ptp(P17));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}
            iiwa7.move(lin(P18));
            try {
    			Thread.sleep(500);
    		} catch (InterruptedException e) {
    			// TODO Automatisch generierter Erfassungsblock
    			e.printStackTrace();
    		}

           

            iiwa7.move(ptpHome());

            rec.stopRecording();
  
            
        }

    }
