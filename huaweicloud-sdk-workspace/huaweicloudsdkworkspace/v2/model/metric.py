# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Metric:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'metric_name': 'str',
        'metric_value': 'float',
        'string_value': 'str'
    }

    attribute_map = {
        'metric_name': 'metric_name',
        'metric_value': 'metric_value',
        'string_value': 'string_value'
    }

    def __init__(self, metric_name=None, metric_value=None, string_value=None):
        r"""Metric

        The model defined in huaweicloud sdk

        :param metric_name: 指标名称。
        :type metric_name: str
        :param metric_value: 指标值。
        :type metric_value: float
        :param string_value: 字符串型指标值，不同指标格式如下： cpu_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;c\&quot;:18.5}] rk：排名，p：进程ID，n：进程名称，c：CPU使用率（%）。 mem_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;m\&quot;:2048}] rk：排名，p：进程ID，n：进程名称，m：内存使用量（MB）。 disk_activity_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;r\&quot;:10485730, \&quot;w\&quot;: 2097152}] rk：排名，p：进程ID，n：进程名称，r：读取速度（Kbps），w：写入速度（Kbps）。 disk_read_top: 同 disk_activity_top 格式。 disk_write_top: 同 disk_activity_top 格式。 net_in_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;r\&quot;:85730, \&quot;s\&quot;:7152}] rk：排名，p：进程ID，n：进程名称，r：接收速度（Kbps），s：发送速度（Kbps）。 net_out_top: 同 net_in_top 格式。 handle_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;h\&quot;:85730}] rk：排名，p：进程ID，n：进程名称，h：句柄数（个）。 gpu_mem_top: [{\&quot;rk\&quot;: 1, \&quot;p\&quot;:1234, \&quot;n\&quot;:\&quot;chrome.exe\&quot;,\&quot;g\&quot;:85730}] rk：排名，p：进程ID，n：进程名称，g：显存使用量（MB）。 inventory_apps: [{\&quot;n\&quot;: \&quot;VLC media player\&quot;, \&quot;v\&quot;: \&quot;3.0.8\&quot;, \&quot;p\&quot;: \&quot;VideoLan\&quot;, \&quot;t\&quot;: \&quot;2025-04-18\&quot;}] n：应用名称，v：版本，p：发布者，t：安装时间。 inventory_services: [{\&quot;n\&quot;: \&quot;AJRouter\&quot;, \&quot;d\&quot;: \&quot;AIJoyn Router Service\&quot;, \&quot;s\&quot;: \&quot;Stopped\&quot;, \&quot;st\&quot;: \&quot;Manual\&quot;}] n：服务名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停），st：启动类型（Automatic 自动启动，Manual 手动启动，Disabled 禁止，Unknown 未知）。 inventory_drivers: [{\&quot;n\&quot;: \&quot;1394ohci\&quot;, \&quot;d\&quot;: \&quot;1394 OHCI Compliant Host Controller\&quot;, \&quot;s\&quot;: \&quot;Stopped\&quot;}] n：驱动名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停）。 inventory_devices: [{\&quot;n\&quot;: \&quot;Token 3000\&quot;, \&quot;vid\&quot;: \&quot;xxxx\&quot;, \&quot;pid\&quot;: \&quot;yyyy\&quot;, \&quot;dr\&quot;: \&quot;zzz.inf\&quot;}] n：设备名称，vid：供应商编号，pid：产品编号，dr：驱动。
        :type string_value: str
        """
        
        

        self._metric_name = None
        self._metric_value = None
        self._string_value = None
        self.discriminator = None

        if metric_name is not None:
            self.metric_name = metric_name
        if metric_value is not None:
            self.metric_value = metric_value
        if string_value is not None:
            self.string_value = string_value

    @property
    def metric_name(self):
        r"""Gets the metric_name of this Metric.

        指标名称。

        :return: The metric_name of this Metric.
        :rtype: str
        """
        return self._metric_name

    @metric_name.setter
    def metric_name(self, metric_name):
        r"""Sets the metric_name of this Metric.

        指标名称。

        :param metric_name: The metric_name of this Metric.
        :type metric_name: str
        """
        self._metric_name = metric_name

    @property
    def metric_value(self):
        r"""Gets the metric_value of this Metric.

        指标值。

        :return: The metric_value of this Metric.
        :rtype: float
        """
        return self._metric_value

    @metric_value.setter
    def metric_value(self, metric_value):
        r"""Sets the metric_value of this Metric.

        指标值。

        :param metric_value: The metric_value of this Metric.
        :type metric_value: float
        """
        self._metric_value = metric_value

    @property
    def string_value(self):
        r"""Gets the string_value of this Metric.

        字符串型指标值，不同指标格式如下： cpu_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"c\":18.5}] rk：排名，p：进程ID，n：进程名称，c：CPU使用率（%）。 mem_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"m\":2048}] rk：排名，p：进程ID，n：进程名称，m：内存使用量（MB）。 disk_activity_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"r\":10485730, \"w\": 2097152}] rk：排名，p：进程ID，n：进程名称，r：读取速度（Kbps），w：写入速度（Kbps）。 disk_read_top: 同 disk_activity_top 格式。 disk_write_top: 同 disk_activity_top 格式。 net_in_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"r\":85730, \"s\":7152}] rk：排名，p：进程ID，n：进程名称，r：接收速度（Kbps），s：发送速度（Kbps）。 net_out_top: 同 net_in_top 格式。 handle_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"h\":85730}] rk：排名，p：进程ID，n：进程名称，h：句柄数（个）。 gpu_mem_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"g\":85730}] rk：排名，p：进程ID，n：进程名称，g：显存使用量（MB）。 inventory_apps: [{\"n\": \"VLC media player\", \"v\": \"3.0.8\", \"p\": \"VideoLan\", \"t\": \"2025-04-18\"}] n：应用名称，v：版本，p：发布者，t：安装时间。 inventory_services: [{\"n\": \"AJRouter\", \"d\": \"AIJoyn Router Service\", \"s\": \"Stopped\", \"st\": \"Manual\"}] n：服务名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停），st：启动类型（Automatic 自动启动，Manual 手动启动，Disabled 禁止，Unknown 未知）。 inventory_drivers: [{\"n\": \"1394ohci\", \"d\": \"1394 OHCI Compliant Host Controller\", \"s\": \"Stopped\"}] n：驱动名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停）。 inventory_devices: [{\"n\": \"Token 3000\", \"vid\": \"xxxx\", \"pid\": \"yyyy\", \"dr\": \"zzz.inf\"}] n：设备名称，vid：供应商编号，pid：产品编号，dr：驱动。

        :return: The string_value of this Metric.
        :rtype: str
        """
        return self._string_value

    @string_value.setter
    def string_value(self, string_value):
        r"""Sets the string_value of this Metric.

        字符串型指标值，不同指标格式如下： cpu_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"c\":18.5}] rk：排名，p：进程ID，n：进程名称，c：CPU使用率（%）。 mem_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"m\":2048}] rk：排名，p：进程ID，n：进程名称，m：内存使用量（MB）。 disk_activity_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"r\":10485730, \"w\": 2097152}] rk：排名，p：进程ID，n：进程名称，r：读取速度（Kbps），w：写入速度（Kbps）。 disk_read_top: 同 disk_activity_top 格式。 disk_write_top: 同 disk_activity_top 格式。 net_in_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"r\":85730, \"s\":7152}] rk：排名，p：进程ID，n：进程名称，r：接收速度（Kbps），s：发送速度（Kbps）。 net_out_top: 同 net_in_top 格式。 handle_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"h\":85730}] rk：排名，p：进程ID，n：进程名称，h：句柄数（个）。 gpu_mem_top: [{\"rk\": 1, \"p\":1234, \"n\":\"chrome.exe\",\"g\":85730}] rk：排名，p：进程ID，n：进程名称，g：显存使用量（MB）。 inventory_apps: [{\"n\": \"VLC media player\", \"v\": \"3.0.8\", \"p\": \"VideoLan\", \"t\": \"2025-04-18\"}] n：应用名称，v：版本，p：发布者，t：安装时间。 inventory_services: [{\"n\": \"AJRouter\", \"d\": \"AIJoyn Router Service\", \"s\": \"Stopped\", \"st\": \"Manual\"}] n：服务名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停），st：启动类型（Automatic 自动启动，Manual 手动启动，Disabled 禁止，Unknown 未知）。 inventory_drivers: [{\"n\": \"1394ohci\", \"d\": \"1394 OHCI Compliant Host Controller\", \"s\": \"Stopped\"}] n：驱动名称，d：描述，s：状态（Running 运行中，Stopped 已停止，Paused 暂停）。 inventory_devices: [{\"n\": \"Token 3000\", \"vid\": \"xxxx\", \"pid\": \"yyyy\", \"dr\": \"zzz.inf\"}] n：设备名称，vid：供应商编号，pid：产品编号，dr：驱动。

        :param string_value: The string_value of this Metric.
        :type string_value: str
        """
        self._string_value = string_value

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, Metric):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
