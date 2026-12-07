"""مولّد تلقائياً — مكتبة python_osc لـ APL.

مكتبة pythonosc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pythonosc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_OSC_FUNCS = {
    "بيثونوسك_بارسينج_سليب_بروتوكول_خطأ": "pythonosc.parsing.slip.ProtocolError",
    "بيثونوسك_بارسينج_سليب_ديكود": "pythonosc.parsing.slip.decode",
    "بيثونوسك_بارسينج_سليب_هل_فاليد": "pythonosc.parsing.slip.is_valid",
    "بيثونوسك_بارسينج_سليب_ينكود": "pythonosc.parsing.slip.encode",
    "بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج": "pythonosc.parsing.framing.SLIPFraming",
    "بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج_ديكود_تدفق": "pythonosc.parsing.framing.SLIPFraming.decode_stream",
    "بيثونوسك_بارسينج_فرامينج_SLIP_فرامينج_ينكود": "pythonosc.parsing.framing.SLIPFraming.encode",
    "بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج": "pythonosc.parsing.framing.BinaryLengthFraming",
    "بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج_ديكود_تدفق": "pythonosc.parsing.framing.BinaryLengthFraming.decode_stream",
    "بيثونوسك_بارسينج_فرامينج_بيناري_طول_فرامينج_ينكود": "pythonosc.parsing.framing.BinaryLengthFraming.encode",
    "بيثونوسك_بارسينج_فرامينج_فرامينج": "pythonosc.parsing.framing.Framing",
    "بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير": "pythonosc.parsing.framing.FramingParser",
    "بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير_ريسيت": "pythonosc.parsing.framing.FramingParser.reset",
    "بيثونوسك_بارسينج_فرامينج_فرامينج_بارسير_فيد": "pythonosc.parsing.framing.FramingParser.feed",
    "بيثونوسك_بارسينج_فرامينج_فرامينج_ديكود_تدفق": "pythonosc.parsing.framing.Framing.decode_stream",
    "بيثونوسك_بارسينج_فرامينج_فرامينج_ينكود": "pythonosc.parsing.framing.Framing.encode",
    "بيثونوسك_بارسينج_نتب_بارس_تيميستامب": "pythonosc.parsing.ntp.parse_timestamp",
    "بيثونوسك_بارسينج_نتب_تيميستامب": "pythonosc.parsing.ntp.Timestamp",
    "بيثونوسك_بارسينج_نتب_سيستيم_وقت_إلى_نتب": "pythonosc.parsing.ntp.system_time_to_ntp",
    "بيثونوسك_بارسينج_نتب_سيستيم_وقت_إلى_نتب_يبوتش": "pythonosc.parsing.ntp.system_time_to_ntp_epoch",
    "بيثونوسك_بارسينج_نتب_نتب_إلى_سيستيم_وقت": "pythonosc.parsing.ntp.ntp_to_system_time",
    "بيثونوسك_بارسينج_نتب_نتب_خطأ": "pythonosc.parsing.ntp.NtpError",
    "بيثونوسك_بارسينج_نتب_نتب_وقت_إلى_سيستيم_يبوتش": "pythonosc.parsing.ntp.ntp_time_to_system_epoch",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_بلوب": "pythonosc.parsing.osc_types.write_blob",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_تاريخ": "pythonosc.parsing.osc_types.write_date",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_داوبل": "pythonosc.parsing.osc_types.write_double",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_رجبا": "pythonosc.parsing.osc_types.write_rgba",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_صحيح": "pythonosc.parsing.osc_types.write_int",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_صحيح_64": "pythonosc.parsing.osc_types.write_int64",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_عشري": "pythonosc.parsing.osc_types.write_float",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_ميدي": "pythonosc.parsing.osc_types.write_midi",
    "بيثونوسك_بارسينج_وسك_أنواع_اكتب_نص": "pythonosc.parsing.osc_types.write_string",
    "بيثونوسك_بارسينج_وسك_أنواع_بارس_خطأ": "pythonosc.parsing.osc_types.ParseError",
    "بيثونوسك_بارسينج_وسك_أنواع_بويلد_خطأ": "pythonosc.parsing.osc_types.BuildError",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_بلوب": "pythonosc.parsing.osc_types.get_blob",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_تاريخ": "pythonosc.parsing.osc_types.get_date",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_تيميتاج": "pythonosc.parsing.osc_types.get_timetag",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_داوبل": "pythonosc.parsing.osc_types.get_double",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_رجبا": "pythonosc.parsing.osc_types.get_rgba",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_صحيح": "pythonosc.parsing.osc_types.get_int",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_صحيح_64": "pythonosc.parsing.osc_types.get_int64",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_عشري": "pythonosc.parsing.osc_types.get_float",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_ميدي": "pythonosc.parsing.osc_types.get_midi",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_نص": "pythonosc.parsing.osc_types.get_string",
    "بيثونوسك_بارسينج_وسك_أنواع_جلب_وينت_64": "pythonosc.parsing.osc_types.get_uint64",
    "بيثونوسك_تكب_كلينت_TCP_ديسباتش_كلينت": "pythonosc.tcp_client.TCPDispatchClient",
    "بيثونوسك_تكب_كلينت_TCP_ديسباتش_كلينت_هاندل_ميساجيس": "pythonosc.tcp_client.TCPDispatchClient.handle_messages",
    "بيثونوسك_تكب_كلينت_TCP_كلينت": "pythonosc.tcp_client.TCPClient",
    "بيثونوسك_تكب_كلينت_TCP_كلينت_أغلق": "pythonosc.tcp_client.TCPClient.close",
    "بيثونوسك_تكب_كلينت_TCP_كلينت_ريسيف": "pythonosc.tcp_client.TCPClient.receive",
    "بيثونوسك_تكب_كلينت_TCP_كلينت_سيند": "pythonosc.tcp_client.TCPClient.send",
    "بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت": "pythonosc.tcp_client.AsyncTCPClient",
    "بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_أغلق": "pythonosc.tcp_client.AsyncTCPClient.close",
    "بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_ريسيف": "pythonosc.tcp_client.AsyncTCPClient.receive",
    "بيثونوسك_تكب_كلينت_اسينك_TCP_كلينت_سيند": "pythonosc.tcp_client.AsyncTCPClient.send",
    "بيثونوسك_تكب_كلينت_اسينك_ديسباتش_TCP_كلينت": "pythonosc.tcp_client.AsyncDispatchTCPClient",
    "بيثونوسك_تكب_كلينت_اسينك_ديسباتش_TCP_كلينت_هاندل_ميساجيس": "pythonosc.tcp_client.AsyncDispatchTCPClient.handle_messages",
    "بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت": "pythonosc.tcp_client.AsyncSimpleTCPClient",
    "بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت_جلب_ميساجيس": "pythonosc.tcp_client.AsyncSimpleTCPClient.get_messages",
    "بيثونوسك_تكب_كلينت_اسينك_سيمبل_TCP_كلينت_سيند_ميساج": "pythonosc.tcp_client.AsyncSimpleTCPClient.send_message",
    "بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت": "pythonosc.tcp_client.SimpleTCPClient",
    "بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت_جلب_ميساجيس": "pythonosc.tcp_client.SimpleTCPClient.get_messages",
    "بيثونوسك_تكب_كلينت_سيمبل_TCP_كلينت_سيند_ميساج": "pythonosc.tcp_client.SimpleTCPClient.send_message",
    "بيثونوسك_ديسباتشير_ديسباتشير": "pythonosc.dispatcher.Dispatcher",
    "بيثونوسك_ديسباتشير_ديسباتشير_استدعاء_هاندليرس_فور_باكيت": "pythonosc.dispatcher.Dispatcher.call_handlers_for_packet",
    "بيثونوسك_ديسباتشير_ديسباتشير_اسينك_استدعاء_هاندليرس_فور_باكيت": "pythonosc.dispatcher.Dispatcher.async_call_handlers_for_packet",
    "بيثونوسك_ديسباتشير_ديسباتشير_ضبط_افتراضي_هاندلير": "pythonosc.dispatcher.Dispatcher.set_default_handler",
    "بيثونوسك_ديسباتشير_ديسباتشير_طبّق": "pythonosc.dispatcher.Dispatcher.map",
    "بيثونوسك_ديسباتشير_ديسباتشير_هاندليرس_فور_ادريس": "pythonosc.dispatcher.Dispatcher.handlers_for_address",
    "بيثونوسك_ديسباتشير_ديسباتشير_ونماب": "pythonosc.dispatcher.Dispatcher.unmap",
    "بيثونوسك_ديسباتشير_هاندلير": "pythonosc.dispatcher.Handler",
    "بيثونوسك_ديسباتشير_هاندلير_اسينك_ينفوك": "pythonosc.dispatcher.Handler.async_invoke",
    "بيثونوسك_ديسباتشير_هاندلير_ينفوك": "pythonosc.dispatcher.Handler.invoke",
    "بيثونوسك_ودب_كلينت_UDP_كلينت": "pythonosc.udp_client.UDPClient",
    "بيثونوسك_ودب_كلينت_UDP_كلينت_أغلق": "pythonosc.udp_client.UDPClient.close",
    "بيثونوسك_ودب_كلينت_UDP_كلينت_ريسيف": "pythonosc.udp_client.UDPClient.receive",
    "بيثونوسك_ودب_كلينت_UDP_كلينت_سيند": "pythonosc.udp_client.UDPClient.send",
    "بيثونوسك_ودب_كلينت_ديسباتش_كلينت": "pythonosc.udp_client.DispatchClient",
    "بيثونوسك_ودب_كلينت_ديسباتش_كلينت_هاندل_ميساجيس": "pythonosc.udp_client.DispatchClient.handle_messages",
    "بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت": "pythonosc.udp_client.SimpleUDPClient",
    "بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت_جلب_ميساجيس": "pythonosc.udp_client.SimpleUDPClient.get_messages",
    "بيثونوسك_ودب_كلينت_سيمبل_UDP_كلينت_سيند_ميساج": "pythonosc.udp_client.SimpleUDPClient.send_message",
    "بيثونوسك_وسك_باكيت_بارس_خطأ": "pythonosc.osc_packet.ParseError",
    "بيثونوسك_وسك_باكيت_تيميد_ميساج": "pythonosc.osc_packet.TimedMessage",
    "بيثونوسك_وسك_باكيت_وسك_باكيت": "pythonosc.osc_packet.OscPacket",
    "بيثونوسك_وسك_بوندل_بارس_خطأ": "pythonosc.osc_bundle.ParseError",
    "بيثونوسك_وسك_بوندل_بويلدير_بويلد_خطأ": "pythonosc.osc_bundle_builder.BuildError",
    "بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير": "pythonosc.osc_bundle_builder.OscBundleBuilder",
    "بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير_أضف_كونتينت": "pythonosc.osc_bundle_builder.OscBundleBuilder.add_content",
    "بيثونوسك_وسك_بوندل_بويلدير_وسك_بوندل_بويلدير_بويلد": "pythonosc.osc_bundle_builder.OscBundleBuilder.build",
    "بيثونوسك_وسك_بوندل_وسك_بوندل": "pythonosc.osc_bundle.OscBundle",
    "بيثونوسك_وسك_بوندل_وسك_بوندل_دجرام_هل_بوندل": "pythonosc.osc_bundle.OscBundle.dgram_is_bundle",
    "بيثونوسك_وسك_بوندل_وسك_بوندل_كونتينت": "pythonosc.osc_bundle.OscBundle.content",
    "بيثونوسك_وسك_تكب_سيرفير_TCP_هاندلير": "pythonosc.osc_tcp_server.TCPHandler",
    "بيثونوسك_وسك_تكب_سيرفير_TCP_هاندلير_هاندل": "pythonosc.osc_tcp_server.TCPHandler.handle",
    "بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير": "pythonosc.osc_tcp_server.AsyncOSCTCPServer",
    "بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_إيقاف": "pythonosc.osc_tcp_server.AsyncOSCTCPServer.stop",
    "بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_بدء": "pythonosc.osc_tcp_server.AsyncOSCTCPServer.start",
    "بيثونوسك_وسك_تكب_سيرفير_اسينك_وسكتكب_سيرفير_هاندل": "pythonosc.osc_tcp_server.AsyncOSCTCPServer.handle",
    "بيثونوسك_وسك_تكب_سيرفير_بلوكينج_وسكتكب_سيرفير": "pythonosc.osc_tcp_server.BlockingOSCTCPServer",
    "بيثونوسك_وسك_تكب_سيرفير_ثريدينج_وسكتكب_سيرفير": "pythonosc.osc_tcp_server.ThreadingOSCTCPServer",
    "بيثونوسك_وسك_تكب_سيرفير_جلب_فرامينج": "pythonosc.osc_tcp_server.get_framing",
    "بيثونوسك_وسك_تكب_سيرفير_فوركينج_وسكتكب_سيرفير": "pythonosc.osc_tcp_server.ForkingOSCTCPServer",
    "بيثونوسك_وسك_تكب_سيرفير_وسكتكب_سيرفير": "pythonosc.osc_tcp_server.OSCTCPServer",
    "بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير": "pythonosc.osc_server.AsyncIOOSCUDPServer",
    "بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير_إنشاء_سيرف_يندبوينت": "pythonosc.osc_server.AsyncIOOSCUDPServer.create_serve_endpoint",
    "بيثونوسك_وسك_سيرفير_اسينك_يوسكودب_سيرفير_سيرف": "pythonosc.osc_server.AsyncIOOSCUDPServer.serve",
    "بيثونوسك_وسك_سيرفير_بلوكينج_وسكودب_سيرفير": "pythonosc.osc_server.BlockingOSCUDPServer",
    "بيثونوسك_وسك_سيرفير_ثريدينج_وسكودب_سيرفير": "pythonosc.osc_server.ThreadingOSCUDPServer",
    "بيثونوسك_وسك_سيرفير_فوركينج_وسكودب_سيرفير": "pythonosc.osc_server.ForkingOSCUDPServer",
    "بيثونوسك_وسك_سيرفير_وسكودب_سيرفير": "pythonosc.osc_server.OSCUDPServer",
    "بيثونوسك_وسك_سيرفير_وسكودب_سيرفير_فيريفي_ريكويست": "pythonosc.osc_server.OSCUDPServer.verify_request",
    "بيثونوسك_وسك_ميساج_بارس_خطأ": "pythonosc.osc_message.ParseError",
    "بيثونوسك_وسك_ميساج_بويلدير_بويلد_خطأ": "pythonosc.osc_message_builder.BuildError",
    "بيثونوسك_وسك_ميساج_بويلدير_بويلد_مسج": "pythonosc.osc_message_builder.build_msg",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير": "pythonosc.osc_message_builder.OscMessageBuilder",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_أضف_ارج": "pythonosc.osc_message_builder.OscMessageBuilder.add_arg",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_بويلد": "pythonosc.osc_message_builder.OscMessageBuilder.build",
    "بيثونوسك_وسك_ميساج_وسك_ميساج": "pythonosc.osc_message.OscMessage",
    "بيثونوسك_وسك_ميساج_وسك_ميساج_دجرام_هل_ميساج": "pythonosc.osc_message.OscMessage.dgram_is_message",
}

PYTHON_OSC_CONSTS = {
    "بيثونوسك_بارسينج_سليب_END": "pythonosc.parsing.slip.END",
    "بيثونوسك_بارسينج_سليب_END_END": "pythonosc.parsing.slip.END_END",
    "بيثونوسك_بارسينج_سليب_ESC": "pythonosc.parsing.slip.ESC",
    "بيثونوسك_بارسينج_سليب_ESC_END": "pythonosc.parsing.slip.ESC_END",
    "بيثونوسك_بارسينج_سليب_ESC_ESC": "pythonosc.parsing.slip.ESC_ESC",
    "بيثونوسك_بارسينج_فرامينج_END": "pythonosc.parsing.framing.END",
    "بيثونوسك_بارسينج_نتب_يميدياتيلي": "pythonosc.parsing.ntp.IMMEDIATELY",
    "بيثونوسك_بارسينج_وسك_أنواع_يميدياتيلي": "pythonosc.parsing.osc_types.IMMEDIATELY",
    "بيثونوسك_تكب_كلينت_MODE_1_1": "pythonosc.tcp_client.MODE_1_1",
    "بيثونوسك_وسك_بوندل_بويلدير_يميدياتيلي": "pythonosc.osc_bundle_builder.IMMEDIATELY",
    "بيثونوسك_وسك_تكب_سيرفير_MODE_1_0": "pythonosc.osc_tcp_server.MODE_1_0",
    "بيثونوسك_وسك_تكب_سيرفير_MODE_1_1": "pythonosc.osc_tcp_server.MODE_1_1",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_ARRAY_START": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_ARRAY_START",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_ARRAY_STOP": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_ARRAY_STOP",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_BLOB": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_BLOB",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_FALSE": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_FALSE",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_FLOAT": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_FLOAT",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_INT": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_INT",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_INT64": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_INT64",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_MIDI": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_MIDI",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_NIL": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_NIL",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_RGBA": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_RGBA",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_TRUE": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_TRUE",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_داوبل": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_DOUBLE",
    "بيثونوسك_وسك_ميساج_بويلدير_وسك_ميساج_بويلدير_ARG_TYPE_نص": "pythonosc.osc_message_builder.OscMessageBuilder.ARG_TYPE_STRING",
}

IMPORT_MODULES = ['pythonosc', 'pythonosc.dispatcher', 'pythonosc.osc_bundle', 'pythonosc.osc_bundle_builder', 'pythonosc.osc_message', 'pythonosc.osc_message_builder', 'pythonosc.osc_packet', 'pythonosc.osc_server', 'pythonosc.osc_tcp_server', 'pythonosc.parsing.framing', 'pythonosc.parsing.ntp', 'pythonosc.parsing.osc_types', 'pythonosc.parsing.slip', 'pythonosc.tcp_client', 'pythonosc.udp_client']
IMPORT_CHECK = r"(?<![\w.])(?:pythonosc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_OSC_HELP = [
    "# python_osc - مكتبة pythonosc للغة APL",
]

_PYTHON_OSC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_osc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_OSC_CONSTS:
        return PYTHON_OSC_CONSTS[word]
    if word in PYTHON_OSC_FUNCS:
        return PYTHON_OSC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_OSC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_OSC_TOKEN.sub(_python_osc_replace, text)
