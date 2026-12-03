# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListDesktopProcessesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'desktop_id': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'desktop_id': 'desktop_id',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, desktop_id=None, offset=None, limit=None):
        r"""ListDesktopProcessesRequest

        The model defined in huaweicloud sdk

        :param desktop_id: 桌面ID。
        :type desktop_id: str
        :param offset: 用于分页查询，查询的起始记录序号，从0开始。
        :type offset: int
        :param limit: 用于分页查询，取值范围0-1000，默认值500。
        :type limit: int
        """
        
        

        self._desktop_id = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        self.desktop_id = desktop_id
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def desktop_id(self):
        r"""Gets the desktop_id of this ListDesktopProcessesRequest.

        桌面ID。

        :return: The desktop_id of this ListDesktopProcessesRequest.
        :rtype: str
        """
        return self._desktop_id

    @desktop_id.setter
    def desktop_id(self, desktop_id):
        r"""Sets the desktop_id of this ListDesktopProcessesRequest.

        桌面ID。

        :param desktop_id: The desktop_id of this ListDesktopProcessesRequest.
        :type desktop_id: str
        """
        self._desktop_id = desktop_id

    @property
    def offset(self):
        r"""Gets the offset of this ListDesktopProcessesRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :return: The offset of this ListDesktopProcessesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListDesktopProcessesRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :param offset: The offset of this ListDesktopProcessesRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListDesktopProcessesRequest.

        用于分页查询，取值范围0-1000，默认值500。

        :return: The limit of this ListDesktopProcessesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListDesktopProcessesRequest.

        用于分页查询，取值范围0-1000，默认值500。

        :param limit: The limit of this ListDesktopProcessesRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ListDesktopProcessesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
