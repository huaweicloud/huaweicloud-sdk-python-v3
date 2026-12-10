# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAssetsRecordsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'start_completed_time': 'str',
        'end_completed_time': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'start_completed_time': 'start_completed_time',
        'end_completed_time': 'end_completed_time',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, start_completed_time=None, end_completed_time=None, offset=None, limit=None):
        r"""ListAssetsRecordsRequest

        The model defined in huaweicloud sdk

        :param start_completed_time: 工单完成起始时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z。不传时默认取当前时间往前6个月；传入时不能早于当前时间往前6个月（仅支持查询近6个月数据）
        :type start_completed_time: str
        :param end_completed_time: 工单完成结束时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z
        :type end_completed_time: str
        :param offset: 偏移量，从 0 开始
        :type offset: int
        :param limit: 每页条目数量
        :type limit: int
        """
        
        

        self._start_completed_time = None
        self._end_completed_time = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if start_completed_time is not None:
            self.start_completed_time = start_completed_time
        if end_completed_time is not None:
            self.end_completed_time = end_completed_time
        self.offset = offset
        self.limit = limit

    @property
    def start_completed_time(self):
        r"""Gets the start_completed_time of this ListAssetsRecordsRequest.

        工单完成起始时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z。不传时默认取当前时间往前6个月；传入时不能早于当前时间往前6个月（仅支持查询近6个月数据）

        :return: The start_completed_time of this ListAssetsRecordsRequest.
        :rtype: str
        """
        return self._start_completed_time

    @start_completed_time.setter
    def start_completed_time(self, start_completed_time):
        r"""Sets the start_completed_time of this ListAssetsRecordsRequest.

        工单完成起始时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z。不传时默认取当前时间往前6个月；传入时不能早于当前时间往前6个月（仅支持查询近6个月数据）

        :param start_completed_time: The start_completed_time of this ListAssetsRecordsRequest.
        :type start_completed_time: str
        """
        self._start_completed_time = start_completed_time

    @property
    def end_completed_time(self):
        r"""Gets the end_completed_time of this ListAssetsRecordsRequest.

        工单完成结束时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z

        :return: The end_completed_time of this ListAssetsRecordsRequest.
        :rtype: str
        """
        return self._end_completed_time

    @end_completed_time.setter
    def end_completed_time(self, end_completed_time):
        r"""Sets the end_completed_time of this ListAssetsRecordsRequest.

        工单完成结束时间，ISO-8601 UTC 时间（带时区），格式如 2024-12-01T16:00:00.000Z

        :param end_completed_time: The end_completed_time of this ListAssetsRecordsRequest.
        :type end_completed_time: str
        """
        self._end_completed_time = end_completed_time

    @property
    def offset(self):
        r"""Gets the offset of this ListAssetsRecordsRequest.

        偏移量，从 0 开始

        :return: The offset of this ListAssetsRecordsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListAssetsRecordsRequest.

        偏移量，从 0 开始

        :param offset: The offset of this ListAssetsRecordsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListAssetsRecordsRequest.

        每页条目数量

        :return: The limit of this ListAssetsRecordsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListAssetsRecordsRequest.

        每页条目数量

        :param limit: The limit of this ListAssetsRecordsRequest.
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
        if not isinstance(other, ListAssetsRecordsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
