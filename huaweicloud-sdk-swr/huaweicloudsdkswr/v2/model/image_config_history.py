# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ImageConfigHistory:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'created': 'str',
        'created_by': 'str'
    }

    attribute_map = {
        'created': 'created',
        'created_by': 'created_by'
    }

    def __init__(self, created=None, created_by=None):
        r"""ImageConfigHistory

        The model defined in huaweicloud sdk

        :param created: 该构建记录的创建时间，UTC时间格式
        :type created: str
        :param created_by: 触发该构建记录的命令
        :type created_by: str
        """
        
        

        self._created = None
        self._created_by = None
        self.discriminator = None

        if created is not None:
            self.created = created
        if created_by is not None:
            self.created_by = created_by

    @property
    def created(self):
        r"""Gets the created of this ImageConfigHistory.

        该构建记录的创建时间，UTC时间格式

        :return: The created of this ImageConfigHistory.
        :rtype: str
        """
        return self._created

    @created.setter
    def created(self, created):
        r"""Sets the created of this ImageConfigHistory.

        该构建记录的创建时间，UTC时间格式

        :param created: The created of this ImageConfigHistory.
        :type created: str
        """
        self._created = created

    @property
    def created_by(self):
        r"""Gets the created_by of this ImageConfigHistory.

        触发该构建记录的命令

        :return: The created_by of this ImageConfigHistory.
        :rtype: str
        """
        return self._created_by

    @created_by.setter
    def created_by(self, created_by):
        r"""Sets the created_by of this ImageConfigHistory.

        触发该构建记录的命令

        :param created_by: The created_by of this ImageConfigHistory.
        :type created_by: str
        """
        self._created_by = created_by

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
        if not isinstance(other, ImageConfigHistory):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
