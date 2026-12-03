# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowSpeedLimitQuotasRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'site_id': 'str',
        'sort_key': 'str',
        'sort_dir': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'site_id': 'site_id',
        'sort_key': 'sort_key',
        'sort_dir': 'sort_dir',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, site_id=None, sort_key=None, sort_dir=None, offset=None, limit=None):
        r"""ShowSpeedLimitQuotasRequest

        The model defined in huaweicloud sdk

        :param site_id: 站点ID，不传则查询所有站点。
        :type site_id: str
        :param sort_key: 排序字段，支持site_id、create_time、update_time、upload_speed_limit、download_speed_limit、enabled。
        :type sort_key: str
        :param sort_dir: 排序方向 desc降序 asc升序
        :type sort_dir: str
        :param offset: 用于分页查询，查询的起始记录序号，从0开始。
        :type offset: int
        :param limit: 用于分页查询，返回数量限制。
        :type limit: int
        """
        
        

        self._site_id = None
        self._sort_key = None
        self._sort_dir = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if site_id is not None:
            self.site_id = site_id
        if sort_key is not None:
            self.sort_key = sort_key
        if sort_dir is not None:
            self.sort_dir = sort_dir
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def site_id(self):
        r"""Gets the site_id of this ShowSpeedLimitQuotasRequest.

        站点ID，不传则查询所有站点。

        :return: The site_id of this ShowSpeedLimitQuotasRequest.
        :rtype: str
        """
        return self._site_id

    @site_id.setter
    def site_id(self, site_id):
        r"""Sets the site_id of this ShowSpeedLimitQuotasRequest.

        站点ID，不传则查询所有站点。

        :param site_id: The site_id of this ShowSpeedLimitQuotasRequest.
        :type site_id: str
        """
        self._site_id = site_id

    @property
    def sort_key(self):
        r"""Gets the sort_key of this ShowSpeedLimitQuotasRequest.

        排序字段，支持site_id、create_time、update_time、upload_speed_limit、download_speed_limit、enabled。

        :return: The sort_key of this ShowSpeedLimitQuotasRequest.
        :rtype: str
        """
        return self._sort_key

    @sort_key.setter
    def sort_key(self, sort_key):
        r"""Sets the sort_key of this ShowSpeedLimitQuotasRequest.

        排序字段，支持site_id、create_time、update_time、upload_speed_limit、download_speed_limit、enabled。

        :param sort_key: The sort_key of this ShowSpeedLimitQuotasRequest.
        :type sort_key: str
        """
        self._sort_key = sort_key

    @property
    def sort_dir(self):
        r"""Gets the sort_dir of this ShowSpeedLimitQuotasRequest.

        排序方向 desc降序 asc升序

        :return: The sort_dir of this ShowSpeedLimitQuotasRequest.
        :rtype: str
        """
        return self._sort_dir

    @sort_dir.setter
    def sort_dir(self, sort_dir):
        r"""Sets the sort_dir of this ShowSpeedLimitQuotasRequest.

        排序方向 desc降序 asc升序

        :param sort_dir: The sort_dir of this ShowSpeedLimitQuotasRequest.
        :type sort_dir: str
        """
        self._sort_dir = sort_dir

    @property
    def offset(self):
        r"""Gets the offset of this ShowSpeedLimitQuotasRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :return: The offset of this ShowSpeedLimitQuotasRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ShowSpeedLimitQuotasRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :param offset: The offset of this ShowSpeedLimitQuotasRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ShowSpeedLimitQuotasRequest.

        用于分页查询，返回数量限制。

        :return: The limit of this ShowSpeedLimitQuotasRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ShowSpeedLimitQuotasRequest.

        用于分页查询，返回数量限制。

        :param limit: The limit of this ShowSpeedLimitQuotasRequest.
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
        if not isinstance(other, ShowSpeedLimitQuotasRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
