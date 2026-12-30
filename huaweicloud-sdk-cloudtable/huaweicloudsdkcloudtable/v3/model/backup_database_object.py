# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BackupDatabaseObject:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'database_name': 'str',
        'objects': 'list[BackupObject]'
    }

    attribute_map = {
        'database_name': 'database_name',
        'objects': 'objects'
    }

    def __init__(self, database_name=None, objects=None):
        r"""BackupDatabaseObject

        The model defined in huaweicloud sdk

        :param database_name: **参数解释**：数据库名称，创建备份任务时用于指定要备份的库。 **约束限制**：不涉及 **取值范围**：长度为1-256个字符，以字母或下划线开头，且第二个字符为字母或数字，后续字符允许：字母、数字、下划线，以及特殊字符 - ~ ! @ # $ % ^ &amp; &lt; &gt; &#x3D; +，需为集群中实际存在的库名。 **默认取值**：不涉及
        :type database_name: str
        :param objects: **参数解释**：该库内需要备份的对象列表。 **约束限制**：为空表示备份整库。 **取值范围**：数组元素个数0-5000。 **默认取值**：不涉及，缺省备份整库。
        :type objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupObject`]
        """
        
        

        self._database_name = None
        self._objects = None
        self.discriminator = None

        self.database_name = database_name
        if objects is not None:
            self.objects = objects

    @property
    def database_name(self):
        r"""Gets the database_name of this BackupDatabaseObject.

        **参数解释**：数据库名称，创建备份任务时用于指定要备份的库。 **约束限制**：不涉及 **取值范围**：长度为1-256个字符，以字母或下划线开头，且第二个字符为字母或数字，后续字符允许：字母、数字、下划线，以及特殊字符 - ~ ! @ # $ % ^ & < > = +，需为集群中实际存在的库名。 **默认取值**：不涉及

        :return: The database_name of this BackupDatabaseObject.
        :rtype: str
        """
        return self._database_name

    @database_name.setter
    def database_name(self, database_name):
        r"""Sets the database_name of this BackupDatabaseObject.

        **参数解释**：数据库名称，创建备份任务时用于指定要备份的库。 **约束限制**：不涉及 **取值范围**：长度为1-256个字符，以字母或下划线开头，且第二个字符为字母或数字，后续字符允许：字母、数字、下划线，以及特殊字符 - ~ ! @ # $ % ^ & < > = +，需为集群中实际存在的库名。 **默认取值**：不涉及

        :param database_name: The database_name of this BackupDatabaseObject.
        :type database_name: str
        """
        self._database_name = database_name

    @property
    def objects(self):
        r"""Gets the objects of this BackupDatabaseObject.

        **参数解释**：该库内需要备份的对象列表。 **约束限制**：为空表示备份整库。 **取值范围**：数组元素个数0-5000。 **默认取值**：不涉及，缺省备份整库。

        :return: The objects of this BackupDatabaseObject.
        :rtype: list[:class:`huaweicloudsdkcloudtable.v3.BackupObject`]
        """
        return self._objects

    @objects.setter
    def objects(self, objects):
        r"""Sets the objects of this BackupDatabaseObject.

        **参数解释**：该库内需要备份的对象列表。 **约束限制**：为空表示备份整库。 **取值范围**：数组元素个数0-5000。 **默认取值**：不涉及，缺省备份整库。

        :param objects: The objects of this BackupDatabaseObject.
        :type objects: list[:class:`huaweicloudsdkcloudtable.v3.BackupObject`]
        """
        self._objects = objects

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
        if not isinstance(other, BackupDatabaseObject):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
