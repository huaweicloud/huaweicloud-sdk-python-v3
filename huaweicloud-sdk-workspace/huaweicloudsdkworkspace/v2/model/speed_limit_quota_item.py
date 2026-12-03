# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SpeedLimitQuotaItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'site_id': 'str',
        'site_name': 'str',
        'upload_speed_limit': 'int',
        'download_speed_limit': 'int',
        'enabled': 'bool',
        'create_time': 'str',
        'update_time': 'str'
    }

    attribute_map = {
        'id': 'id',
        'site_id': 'site_id',
        'site_name': 'site_name',
        'upload_speed_limit': 'upload_speed_limit',
        'download_speed_limit': 'download_speed_limit',
        'enabled': 'enabled',
        'create_time': 'create_time',
        'update_time': 'update_time'
    }

    def __init__(self, id=None, site_id=None, site_name=None, upload_speed_limit=None, download_speed_limit=None, enabled=None, create_time=None, update_time=None):
        r"""SpeedLimitQuotaItem

        The model defined in huaweicloud sdk

        :param id: 配额记录ID。
        :type id: str
        :param site_id: 站点ID。
        :type site_id: str
        :param site_name: 站点名称。
        :type site_name: str
        :param upload_speed_limit: 上传限速值（Mb/s）。
        :type upload_speed_limit: int
        :param download_speed_limit: 下载限速值（Mb/s）。
        :type download_speed_limit: int
        :param enabled: 是否启用限速。
        :type enabled: bool
        :param create_time: 创建时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。
        :type create_time: str
        :param update_time: 更新时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。
        :type update_time: str
        """
        
        

        self._id = None
        self._site_id = None
        self._site_name = None
        self._upload_speed_limit = None
        self._download_speed_limit = None
        self._enabled = None
        self._create_time = None
        self._update_time = None
        self.discriminator = None

        if id is not None:
            self.id = id
        self.site_id = site_id
        if site_name is not None:
            self.site_name = site_name
        self.upload_speed_limit = upload_speed_limit
        self.download_speed_limit = download_speed_limit
        self.enabled = enabled
        if create_time is not None:
            self.create_time = create_time
        if update_time is not None:
            self.update_time = update_time

    @property
    def id(self):
        r"""Gets the id of this SpeedLimitQuotaItem.

        配额记录ID。

        :return: The id of this SpeedLimitQuotaItem.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this SpeedLimitQuotaItem.

        配额记录ID。

        :param id: The id of this SpeedLimitQuotaItem.
        :type id: str
        """
        self._id = id

    @property
    def site_id(self):
        r"""Gets the site_id of this SpeedLimitQuotaItem.

        站点ID。

        :return: The site_id of this SpeedLimitQuotaItem.
        :rtype: str
        """
        return self._site_id

    @site_id.setter
    def site_id(self, site_id):
        r"""Sets the site_id of this SpeedLimitQuotaItem.

        站点ID。

        :param site_id: The site_id of this SpeedLimitQuotaItem.
        :type site_id: str
        """
        self._site_id = site_id

    @property
    def site_name(self):
        r"""Gets the site_name of this SpeedLimitQuotaItem.

        站点名称。

        :return: The site_name of this SpeedLimitQuotaItem.
        :rtype: str
        """
        return self._site_name

    @site_name.setter
    def site_name(self, site_name):
        r"""Sets the site_name of this SpeedLimitQuotaItem.

        站点名称。

        :param site_name: The site_name of this SpeedLimitQuotaItem.
        :type site_name: str
        """
        self._site_name = site_name

    @property
    def upload_speed_limit(self):
        r"""Gets the upload_speed_limit of this SpeedLimitQuotaItem.

        上传限速值（Mb/s）。

        :return: The upload_speed_limit of this SpeedLimitQuotaItem.
        :rtype: int
        """
        return self._upload_speed_limit

    @upload_speed_limit.setter
    def upload_speed_limit(self, upload_speed_limit):
        r"""Sets the upload_speed_limit of this SpeedLimitQuotaItem.

        上传限速值（Mb/s）。

        :param upload_speed_limit: The upload_speed_limit of this SpeedLimitQuotaItem.
        :type upload_speed_limit: int
        """
        self._upload_speed_limit = upload_speed_limit

    @property
    def download_speed_limit(self):
        r"""Gets the download_speed_limit of this SpeedLimitQuotaItem.

        下载限速值（Mb/s）。

        :return: The download_speed_limit of this SpeedLimitQuotaItem.
        :rtype: int
        """
        return self._download_speed_limit

    @download_speed_limit.setter
    def download_speed_limit(self, download_speed_limit):
        r"""Sets the download_speed_limit of this SpeedLimitQuotaItem.

        下载限速值（Mb/s）。

        :param download_speed_limit: The download_speed_limit of this SpeedLimitQuotaItem.
        :type download_speed_limit: int
        """
        self._download_speed_limit = download_speed_limit

    @property
    def enabled(self):
        r"""Gets the enabled of this SpeedLimitQuotaItem.

        是否启用限速。

        :return: The enabled of this SpeedLimitQuotaItem.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this SpeedLimitQuotaItem.

        是否启用限速。

        :param enabled: The enabled of this SpeedLimitQuotaItem.
        :type enabled: bool
        """
        self._enabled = enabled

    @property
    def create_time(self):
        r"""Gets the create_time of this SpeedLimitQuotaItem.

        创建时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。

        :return: The create_time of this SpeedLimitQuotaItem.
        :rtype: str
        """
        return self._create_time

    @create_time.setter
    def create_time(self, create_time):
        r"""Sets the create_time of this SpeedLimitQuotaItem.

        创建时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。

        :param create_time: The create_time of this SpeedLimitQuotaItem.
        :type create_time: str
        """
        self._create_time = create_time

    @property
    def update_time(self):
        r"""Gets the update_time of this SpeedLimitQuotaItem.

        更新时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。

        :return: The update_time of this SpeedLimitQuotaItem.
        :rtype: str
        """
        return self._update_time

    @update_time.setter
    def update_time(self, update_time):
        r"""Sets the update_time of this SpeedLimitQuotaItem.

        更新时间，UTC时间，格式为RFC3339，例如2024-01-01T00:00:00Z。

        :param update_time: The update_time of this SpeedLimitQuotaItem.
        :type update_time: str
        """
        self._update_time = update_time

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
        if not isinstance(other, SpeedLimitQuotaItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
