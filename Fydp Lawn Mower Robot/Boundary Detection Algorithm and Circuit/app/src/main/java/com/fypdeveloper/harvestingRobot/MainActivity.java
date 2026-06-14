package com.fypdeveloper.harvestingRobot;

import android.app.Activity;
import android.os.*;
import android.view.*;
import android.widget.*;
import android.content.*;
import android.graphics.*;
import android.util.*;
import android.webkit.*;

import java.util.*;

import android.webkit.WebView;
import android.location.Location;
import android.location.LocationManager;
import android.location.LocationListener;
import android.Manifest;
import android.content.pm.PackageManager;

public class MainActivity extends Activity {
	
	
	private String query = "";
	private String url = "";
	private String lon = "";
	private String lat = "";
	private String q1 = "";
	private String q2 = "";
	private String q3 = "";
	private String addr = "";
	private String command = "";
	private boolean connected = false;
	
	private WebView webview1;
	
	private LocationManager location_manager;
	private LocationListener _location_manager_location_listener;
	private RequestNetwork web_request;
	private RequestNetwork.RequestListener _web_request_request_listener;
	@Override
	protected void onCreate(Bundle _savedInstanceState) {
		super.onCreate(_savedInstanceState);
		setContentView(R.layout.main);
		initialize(_savedInstanceState);
		if (Build.VERSION.SDK_INT >= 23) {
			if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_DENIED) {
				requestPermissions(new String[] {Manifest.permission.ACCESS_FINE_LOCATION}, 1000);
			}
			else {
				initializeLogic();
			}
		}
		else {
			initializeLogic();
		}
	}
	@Override
	public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
		super.onRequestPermissionsResult(requestCode, permissions, grantResults);
		if (requestCode == 1000) {
			initializeLogic();
		}
	}
	
	private void initialize(Bundle _savedInstanceState) {
		
		webview1 = (WebView) findViewById(R.id.webview1);
		webview1.getSettings().setJavaScriptEnabled(true);
		webview1.getSettings().setSupportZoom(true);
		location_manager = (LocationManager) getSystemService(Context.LOCATION_SERVICE);
		web_request = new RequestNetwork(this);
		
		webview1.setWebViewClient(new WebViewClient() {
			@Override
			public void onPageStarted(WebView _param1, String _param2, Bitmap _param3) {
				final String _url = _param2;
				
				super.onPageStarted(_param1, _param2, _param3);
			}
			
			@Override
			public void onPageFinished(WebView _param1, String _param2) {
				final String _url = _param2;
				
				super.onPageFinished(_param1, _param2);
			}
		});
		
		_location_manager_location_listener = new LocationListener() {
			@Override
			public void onLocationChanged(Location _param1) {
				final double _lat = _param1.getLatitude();
				final double _lng = _param1.getLongitude();
				final double _acc = _param1.getAccuracy();
				url = "https://pill.uxeer.org/myhome/location.php?";
				q1 = "lon=";
				lon = String.valueOf(_lng);
				q2 = "&lat=";
				lat = String.valueOf(_lat);
				_addrs(Double.parseDouble(lat), Double.parseDouble(lon));
				q3 = "&addr=";
				query = url.concat(q1).concat(lon.concat(q2.concat(lat.concat(q3.concat(addr)))));
				web_request.startRequestNetwork(RequestNetworkController.GET, query, "&us=1", _web_request_request_listener);
				//SketchwareUtil.showMessage(getApplicationContext(), query);
				//SketchwareUtil.showMessage(getApplicationContext(), "hola");
			}
			@Override
			public void onStatusChanged(String provider, int status, Bundle extras) {}
			@Override
			public void onProviderEnabled(String provider) {}
			@Override
			public void onProviderDisabled(String provider) {}
		};
		
		_web_request_request_listener = new RequestNetwork.RequestListener() {
			@Override
			public void onResponse(String _param1, String _param2) {
				final String _tag = _param1;
				final String _response = _param2;
				
			}
			
			@Override
			public void onErrorResponse(String _param1, String _param2) {
				final String _tag = _param1;
				final String _message = _param2;
				
			}
		};
	}
	private void initializeLogic() {
		if (Build.VERSION.SDK_INT >= 23) {if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED) {
				location_manager.requestLocationUpdates(LocationManager.NETWORK_PROVIDER, 1, 1, _location_manager_location_listener);
			}
		}
		else {
			location_manager.requestLocationUpdates(LocationManager.NETWORK_PROVIDER, 1, 1, _location_manager_location_listener);
		}
		_check();
		if (connected) {
			webview1.loadUrl("file:///android_res/raw/index.html?splash=1");
		}
		else {
			webview1.loadUrl("file:///android_res/raw/index.html?splash=1");
		}
	}
	
	@Override
	protected void onActivityResult(int _requestCode, int _resultCode, Intent _data) {
		
		super.onActivityResult(_requestCode, _resultCode, _data);
		
		switch (_requestCode) {
			
			default:
			break;
		}
	}
	
	@Override
	public void onBackPressed() {
		if (webview1.canGoBack()) {
			webview1.goBack();
		}
		else {
			finish();
		}
	}
	private void _check () {
		try {
			command = "ping -c 1 192.168.4.1";
			connected = (Runtime.getRuntime().exec (command).waitFor() == 0); } catch (Exception e){ showMessage(e.toString());}
	}
	
	
	private void _addrs (final double _la, final double _lo) {
		android.location.Address address; android.location.Geocoder gc = new android.location.Geocoder(MainActivity.this); 
		try { 
			if(gc.isPresent()){ List<android.location.Address>
				list = gc.getFromLocation(_la, _lo,1); 
				address = list.get(0); 
				String addressd = list.get(0).getAddressLine(0);
				//SketchwareUtil.showMessage(getApplicationContext(), addressd);
				addr = addressd;
			} 
		}catch(Exception e) {
		}
		
	}
	
	
	@Deprecated
	public void showMessage(String _s) {
		Toast.makeText(getApplicationContext(), _s, Toast.LENGTH_SHORT).show();
	}
	
	@Deprecated
	public int getLocationX(View _v) {
		int _location[] = new int[2];
		_v.getLocationInWindow(_location);
		return _location[0];
	}
	
	@Deprecated
	public int getLocationY(View _v) {
		int _location[] = new int[2];
		_v.getLocationInWindow(_location);
		return _location[1];
	}
	
	@Deprecated
	public int getRandom(int _min, int _max) {
		Random random = new Random();
		return random.nextInt(_max - _min + 1) + _min;
	}
	
	@Deprecated
	public ArrayList<Double> getCheckedItemPositionsToArray(ListView _list) {
		ArrayList<Double> _result = new ArrayList<Double>();
		SparseBooleanArray _arr = _list.getCheckedItemPositions();
		for (int _iIdx = 0; _iIdx < _arr.size(); _iIdx++) {
			if (_arr.valueAt(_iIdx))
			_result.add((double)_arr.keyAt(_iIdx));
		}
		return _result;
	}
	
	@Deprecated
	public float getDip(int _input){
		return TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, _input, getResources().getDisplayMetrics());
	}
	
	@Deprecated
	public int getDisplayWidthPixels(){
		return getResources().getDisplayMetrics().widthPixels;
	}
	
	@Deprecated
	public int getDisplayHeightPixels(){
		return getResources().getDisplayMetrics().heightPixels;
	}
	
}
