# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DesktopProcessNetworkInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'send_bytes_per_sec': 'int',
        'recv_bytes_per_sec': 'int'
    }

    attribute_map = {
        'send_bytes_per_sec': 'send_bytes_per_sec',
        'recv_bytes_per_sec': 'recv_bytes_per_sec'
    }

    def __init__(self, send_bytes_per_sec=None, recv_bytes_per_sec=None):
        r"""DesktopProcessNetworkInfo

        The model defined in huaweicloud sdk

        :param send_bytes_per_sec: 每秒网络发送字节数。
        :type send_bytes_per_sec: int
        :param recv_bytes_per_sec: 每秒网络接收字节数。
        :type recv_bytes_per_sec: int
        """
        
        

        self._send_bytes_per_sec = None
        self._recv_bytes_per_sec = None
        self.discriminator = None

        if send_bytes_per_sec is not None:
            self.send_bytes_per_sec = send_bytes_per_sec
        if recv_bytes_per_sec is not None:
            self.recv_bytes_per_sec = recv_bytes_per_sec

    @property
    def send_bytes_per_sec(self):
        r"""Gets the send_bytes_per_sec of this DesktopProcessNetworkInfo.

        每秒网络发送字节数。

        :return: The send_bytes_per_sec of this DesktopProcessNetworkInfo.
        :rtype: int
        """
        return self._send_bytes_per_sec

    @send_bytes_per_sec.setter
    def send_bytes_per_sec(self, send_bytes_per_sec):
        r"""Sets the send_bytes_per_sec of this DesktopProcessNetworkInfo.

        每秒网络发送字节数。

        :param send_bytes_per_sec: The send_bytes_per_sec of this DesktopProcessNetworkInfo.
        :type send_bytes_per_sec: int
        """
        self._send_bytes_per_sec = send_bytes_per_sec

    @property
    def recv_bytes_per_sec(self):
        r"""Gets the recv_bytes_per_sec of this DesktopProcessNetworkInfo.

        每秒网络接收字节数。

        :return: The recv_bytes_per_sec of this DesktopProcessNetworkInfo.
        :rtype: int
        """
        return self._recv_bytes_per_sec

    @recv_bytes_per_sec.setter
    def recv_bytes_per_sec(self, recv_bytes_per_sec):
        r"""Sets the recv_bytes_per_sec of this DesktopProcessNetworkInfo.

        每秒网络接收字节数。

        :param recv_bytes_per_sec: The recv_bytes_per_sec of this DesktopProcessNetworkInfo.
        :type recv_bytes_per_sec: int
        """
        self._recv_bytes_per_sec = recv_bytes_per_sec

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
        if not isinstance(other, DesktopProcessNetworkInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
