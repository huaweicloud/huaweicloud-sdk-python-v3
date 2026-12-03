# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DesktopProcessDiskInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'io_read_bytes_per_sec': 'int',
        'io_write_bytes_per_sec': 'int'
    }

    attribute_map = {
        'io_read_bytes_per_sec': 'io_read_bytes_per_sec',
        'io_write_bytes_per_sec': 'io_write_bytes_per_sec'
    }

    def __init__(self, io_read_bytes_per_sec=None, io_write_bytes_per_sec=None):
        r"""DesktopProcessDiskInfo

        The model defined in huaweicloud sdk

        :param io_read_bytes_per_sec: 每秒磁盘读字节数。
        :type io_read_bytes_per_sec: int
        :param io_write_bytes_per_sec: 每秒磁盘写字节数。
        :type io_write_bytes_per_sec: int
        """
        
        

        self._io_read_bytes_per_sec = None
        self._io_write_bytes_per_sec = None
        self.discriminator = None

        if io_read_bytes_per_sec is not None:
            self.io_read_bytes_per_sec = io_read_bytes_per_sec
        if io_write_bytes_per_sec is not None:
            self.io_write_bytes_per_sec = io_write_bytes_per_sec

    @property
    def io_read_bytes_per_sec(self):
        r"""Gets the io_read_bytes_per_sec of this DesktopProcessDiskInfo.

        每秒磁盘读字节数。

        :return: The io_read_bytes_per_sec of this DesktopProcessDiskInfo.
        :rtype: int
        """
        return self._io_read_bytes_per_sec

    @io_read_bytes_per_sec.setter
    def io_read_bytes_per_sec(self, io_read_bytes_per_sec):
        r"""Sets the io_read_bytes_per_sec of this DesktopProcessDiskInfo.

        每秒磁盘读字节数。

        :param io_read_bytes_per_sec: The io_read_bytes_per_sec of this DesktopProcessDiskInfo.
        :type io_read_bytes_per_sec: int
        """
        self._io_read_bytes_per_sec = io_read_bytes_per_sec

    @property
    def io_write_bytes_per_sec(self):
        r"""Gets the io_write_bytes_per_sec of this DesktopProcessDiskInfo.

        每秒磁盘写字节数。

        :return: The io_write_bytes_per_sec of this DesktopProcessDiskInfo.
        :rtype: int
        """
        return self._io_write_bytes_per_sec

    @io_write_bytes_per_sec.setter
    def io_write_bytes_per_sec(self, io_write_bytes_per_sec):
        r"""Sets the io_write_bytes_per_sec of this DesktopProcessDiskInfo.

        每秒磁盘写字节数。

        :param io_write_bytes_per_sec: The io_write_bytes_per_sec of this DesktopProcessDiskInfo.
        :type io_write_bytes_per_sec: int
        """
        self._io_write_bytes_per_sec = io_write_bytes_per_sec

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
        if not isinstance(other, DesktopProcessDiskInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
